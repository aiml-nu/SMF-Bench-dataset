"""Improved RAG for SMF-Bench (2026-12-01): contextual retrieval (Anthropic 2024) and/or reranking (Qwen3-Reranker-4B).

usage: ~/vllmenv/bin/python -I retrieve_crag.py rag_rr|crag|crag_rr --items f.jsonl --name out [--words 2000]
                                                 [--exclude-sources f.json] [--device cuda]
  rag_rr : same chunks and hybrid search as rag/scripts/retrieve.py, then the top 50 reranked by Qwen3-Reranker-4B.
  crag   : each chunk prefixed with its Haiku-written context (crag/contexts.jsonl) for embedding + BM25 and in the prompt.
  crag_rr: crag + reranking.
Same query text (stem + options), same reciprocal-rank fusion (k 60, top 100 per list) and same word budget as retrieve.py.
Writes crag/retrieval/<name>.jsonl: {id, context, units, rids}.
"""
import sys, os, json, re
import numpy as np, torch
sys.path.insert(0, '/home/zahra/smf_kb/rag/scripts')
sys.path.insert(0, '/home/zahra/NAMRC 2027/evaluation/common')
a = sys.argv
MODE = a[1]
DEV = a[a.index('--device') + 1] if '--device' in a else 'cuda'
sys.argv = [a[0], '--device', DEV]           # embed.py reads --device at import
import embed, bench
from transformers import AutoTokenizer, AutoModelForCausalLM

KB = '/home/zahra/smf_kb'
HERE = os.path.join(KB, 'crag')
WORDS = int(a[a.index('--words') + 1]) if '--words' in a else 2000
ITEMS = a[a.index('--items') + 1]
NAME = a[a.index('--name') + 1]
EXCLUDE = set(json.load(open(a[a.index('--exclude-sources') + 1]))) if '--exclude-sources' in a else set()
TASK = 'Instruct: Given an exam question on sheet metal forming, retrieve passages that help answer it\nQuery:'
RR_TASK = 'Given an exam question on sheet metal forming, judge whether the passage helps answer it'
TOK = re.compile(r'[a-z0-9]+(?:[.\-][a-z0-9]+)*')
CTXT = MODE.startswith('crag')
RERANK = MODE.endswith('_rr')

units = [json.loads(l) for l in open(os.path.join(KB, 'rag', 'chunks.jsonl'))]
if CTXT:
    ctx = {json.loads(l)['cid']: json.loads(l)['context'] for l in open(os.path.join(HERE, 'contexts.jsonl'))}
    missing = sum(u['cid'] not in ctx for u in units)
    assert missing < 50, f'{missing} chunks have no context yet'
    for u in units:
        u['body'] = (ctx.get(u['cid'], '') + '\n' + u['text']).strip()
    ep = os.path.join(HERE, 'emb_ctx.npy')
    if os.path.exists(ep):
        emb = np.load(ep).astype(np.float32)
    else:
        tok, mod = embed.load_model()
        emb = embed.encode([u['body'] for u in units], tok, mod); np.save(ep, emb); emb = emb.astype(np.float32)
        del mod; torch.cuda.empty_cache()
else:
    for u in units:
        u['body'] = u['text']
    emb = np.load(os.path.join(KB, 'rag', 'emb_chunks.npy')).astype(np.float32)
keep = [j for j, u in enumerate(units) if u['rid'] not in EXCLUDE]
units, emb = [units[j] for j in keep], emb[keep]

# BM25 (same parameters as retrieve.py)
import math, collections
docs = [TOK.findall(u['body'].lower()) for u in units]
df = collections.Counter(t for d in docs for t in set(d)); N = len(docs); avg = sum(map(len, docs)) / N
idf = {t: math.log(1 + (N - n + .5) / (n + .5)) for t, n in df.items()}
post = collections.defaultdict(list)
for j, d in enumerate(docs):
    for t, f in collections.Counter(d).items():
        post[t].append((j, f * 2.5 / (f + 1.5 * (.25 + .75 * len(d) / avg))))
def bm25(q):
    s = np.zeros(N, dtype=np.float32)
    for t in set(TOK.findall(q.lower())):
        for j, w in post.get(t, ()):
            s[j] += idf[t] * w
    return s

def query_text(i):
    q = i['stem']
    if i.get('options'):
        q += '\n' + '\n'.join(f'{k}) {v}' for k, v in i['options'].items())
    return q

items = [json.loads(l) for l in open(ITEMS)]
etok, emod = embed.load_model()
qemb = embed.encode([TASK + query_text(i) for i in items], etok, emod).astype(np.float32)
del emod; torch.cuda.empty_cache()

if RERANK:
    RM = '/data/zahra/hf_cache/hub/models--Qwen--Qwen3-Reranker-4B/snapshots'
    RM = os.path.join(RM, os.listdir(RM)[0])
    rtok = AutoTokenizer.from_pretrained(RM, padding_side='left')
    rmod = AutoModelForCausalLM.from_pretrained(RM, torch_dtype=torch.float16).to(DEV).eval()
    yes, no = rtok.convert_tokens_to_ids('yes'), rtok.convert_tokens_to_ids('no')
    PRE = ('<|im_start|>system\nJudge whether the Document meets the requirements based on the Query and the Instruct '
           'provided. Note that the answer can only be "yes" or "no".<|im_end|>\n<|im_start|>user\n')
    SUF = '<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'

    @torch.inference_mode()
    def rerank(q, docs, bs=10):
        out = []
        for s in range(0, len(docs), bs):
            txt = [PRE + f'<Instruct>: {RR_TASK}\n<Query>: {q}\n<Document>: {d}' + SUF for d in docs[s:s + bs]]
            b = rtok(txt, padding=True, truncation=True, max_length=2048, return_tensors='pt').to(DEV)
            lg = rmod(**b).logits[:, -1, [no, yes]].float()
            out += torch.softmax(lg, -1)[:, 1].cpu().tolist()
        return out

os.makedirs(os.path.join(HERE, 'retrieval'), exist_ok=True)
with open(os.path.join(HERE, 'retrieval', NAME + '.jsonl'), 'w', encoding='utf-8') as out:
    for n, i in enumerate(items):
        q = query_text(i)
        rank = np.zeros(N)
        for s in (emb @ qemb[n], bm25(q)):
            top = np.argsort(-s)[:100]
            rank[top] += 1 / (60 + np.arange(1, len(top) + 1))
        order = [j for j in np.argsort(-rank) if rank[j] > 0]
        if RERANK:
            cand = order[:50]
            sc = rerank(q, [units[j]['body'] for j in cand])
            order = [cand[k] for k in np.argsort(-np.array(sc))]
        picked, words = [], 0
        for j in order:
            w = units[j]['body'].split()
            if words >= WORDS:
                break
            if words + len(w) <= WORDS + 100:
                picked.append(j); words += len(w)
        out.write(json.dumps({'id': i['id'], 'context': '\n\n'.join(f'[{k + 1}] ' + units[j]['body'] for k, j in enumerate(picked)),
                              'units': [units[j]['cid'] for j in picked], 'rids': sorted({units[j]['rid'] for j in picked})},
                             ensure_ascii=False) + '\n')
        if n % 100 == 0:
            print(n, '/', len(items), flush=True)
print('wrote', len(items), 'contexts')

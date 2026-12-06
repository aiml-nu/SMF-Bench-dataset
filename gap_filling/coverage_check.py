"""[phase 2, items_def2] Do the new gap-topic refs contain what is needed to answer the benchmark items of the 3 gap topics?
BM25 top-6 chunks (query = stem + key) -> Argon: covered / partly / not. Resumable. Out: coverage.jsonl
usage: python -I coverage.py [--workers 8]"""
import json, glob, re, sys, os, math, collections, threading, time
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from dotenv import dotenv_values
from google import genai
from google.genai import types
ROOT = '/home/zahra/NAMRC 2027'; C = '/home/zahra/smf_kb/new_refs/coverage'
TOK = re.compile(r'[a-z0-9]+(?:[.\-][a-z0-9]+)*')
STOP = set('the a an of in on to and or for is are be by with as at from that this which what how why when does do it its into than then their there these those was were can will would should not no'.split())
gc = genai.Client(api_key=dotenv_values(ROOT + '/pipeline/.env')['GEMINI_API_KEY'])
units = [dict(ref_id=u['rid'], title='', text=u['text']) for l in open('/home/zahra/smf_kb/rag/chunks.jsonl') for u in [json.loads(l)]]
RID = np.array([u['ref_id'] for u in units])
docs = [[t for t in TOK.findall((u['title'] + ' ' + u['text']).lower()) if t not in STOP] for u in units]
df = collections.Counter(t for d in docs for t in set(d)); N = len(docs); avg = sum(map(len, docs)) / N
idf = {t: math.log(1 + (N - n + .5) / (n + .5)) for t, n in df.items()}
post = collections.defaultdict(list)
for j, d in enumerate(docs):
    for t, f in collections.Counter(d).items():
        post[t].append((j, f * 2.5 / (f + 1.5 * (.25 + .75 * len(d) / avg))))
def bm25(q):
    s = np.zeros(N, dtype=np.float32)
    for t in set(TOK.findall(q.lower())) - STOP:
        for j, w in post.get(t, ()): s[j] += idf[t] * w
    return s

exec(open('/home/zahra/smf_kb/new_refs/coverage/items_def2.py').read())
print('items', len(items), flush=True)
PROMPT = """You check whether a set of reference passages contains the knowledge needed to answer an exam question on sheet metal forming.
QUESTION:
{q}
CORRECT ANSWER (key):
{k}

PASSAGES:
{p}

Judge only from the passages (not your own knowledge). Would a reader who sees ONLY these passages find the facts, rule, data or method needed to reach the correct answer?
- "covered": the needed knowledge is clearly stated (for a calculation: the formula/method and needed data, or the same result).
- "partly": some of the needed knowledge is there, but an important part is missing.
- "not": the passages do not contain the needed knowledge.
Return JSON: {{"verdict": "covered|partly|not", "passages": [numbers used], "missing": "short note on what is missing (empty if covered)"}}"""
out = C + '/coverage2_oldlso.jsonl'
E = np.load('/home/zahra/smf_kb/rag/emb_chunks.npy').astype(np.float32); QE = dict(zip(json.load(open(C + '/qemb2_ids.json')), np.load(C + '/qemb2.npy').astype(np.float32)))
TOPK = 8
done = {json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set()
lock = threading.Lock()
def one(x):
    q = x['stem'] + ('\n' + '\n'.join(f'{k}) {v}' for k, v in x['options'].items()) if x.get('options') else '')
    own = RID == x['source_id']
    b = bm25(q + ' ' + key(x)); b[own] = -1e9; d = E @ QE[x['id']]; d[own] = -1e9
    lex = np.argsort(-b)[:100]; den = np.argsort(-d)[:100]
    rrf = collections.defaultdict(float)
    for rank, j in enumerate(lex): rrf[j] += 1 / (60 + rank)
    for rank, j in enumerate(den): rrf[j] += 1 / (60 + rank)
    top = sorted(rrf, key=lambda j: -rrf[j])[:TOPK]
    p = '\n\n'.join(f"[{i+1}] ({units[j]['ref_id']})\n{units[j]['text']}" for i, j in enumerate(top))
    for a in range(5):
        try:
            r = gc.models.generate_content(model='gemini-4-argon', contents=PROMPT.format(q=q, k=key(x), p=p),
                                           config=types.GenerateContentConfig(response_mime_type='application/json'))
            v = json.loads(r.text); break
        except Exception as e:
            print('retry', x['id'], str(e)[:100], flush=True); time.sleep(10 * (a + 1))
    else: return
    if isinstance(v, list): v = v[0]
    rec = {'id': x['id'], 'topics': topic_of(x), 'level': x['level'], 'sub': x.get('sublevel'), 'category': x['category'], 'subtopic': x['subtopic'],
           'verdict': v.get('verdict'), 'missing': v.get('missing', ''),
           'refs': [units[top[i - 1]]['ref_id'] for i in v.get('passages', []) if isinstance(i, int) and 1 <= i <= TOPK]}
    with lock, open(out, 'a') as f: f.write(json.dumps(rec) + '\n')
W = int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 8
with ThreadPoolExecutor(W) as ex: list(ex.map(one, [x for x in items if x['id'] not in done]))
print('COVERAGE DONE', flush=True)

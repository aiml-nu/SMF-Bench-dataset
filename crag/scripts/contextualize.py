"""Contextual retrieval (Anthropic, 2024) for the SMF-Bench RAG chunks: Claude Haiku 5.5 writes a 1-2 sentence context
that situates each chunk in its source document; the context is later prepended to the chunk for embedding + BM25.

usage: ~/smfvenv/bin/python -I contextualize.py submit|status|collect
Document view given to the model (whole books do not fit): source title + first ~1,200 words of the source
+ the previous chunk + the chunk + the next chunk. Prompt = Anthropic's contextual-retrieval prompt.
Batch API (half price), split into parts of <= 5,000 requests. Output: crag/contexts.jsonl {cid, context}.
"""
import sys, os, json, csv
from dotenv import dotenv_values
import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = 'claude-haiku-5-5'
PART = 5000
META = os.path.join(HERE, 'batches.json')
OUT = os.path.join(HERE, 'contexts.jsonl')
PROMPT = ("<document>\n{doc}\n</document>\nHere is the chunk we want to situate within the whole document\n"
          "<chunk>\n{chunk}\n</chunk>\nPlease give a short succinct context to situate this chunk within the overall "
          "document for the purposes of improving search retrieval of the chunk. Answer only with the succinct context "
          "and nothing else.")

env = dotenv_values('/home/zahra/NAMRC 2027/pipeline/.env')
vals = [v for v in env.values() if v]
api = [v for v in vals if v.startswith('sk-ant-api')]
key = api[0] if api else next(v for v in vals if v.startswith('sk-ant-'))
ws = None if api else next((v for v in vals if v.startswith('wrkspc_')), None)
client = anthropic.Anthropic(api_key=key, default_headers={'anthropic-workspace-id': ws} if ws else None)
CMD = sys.argv[1]

if CMD == 'submit':
    chunks = [json.loads(l) for l in open('/home/zahra/smf_kb/rag/chunks.jsonl', encoding='utf-8')]
    title = {}
    for r in csv.DictReader(open('/home/zahra/NAMRC 2027/References_inventory.csv', encoding='utf-8')):
        title['R%04d' % int(r['id'])] = (r.get('title') or '').strip()
    by_rid = {}
    for c in chunks:
        by_rid.setdefault(c['rid'], []).append(c)
    done = {json.loads(l)['cid'] for l in open(OUT)} if os.path.exists(OUT) else set()
    reqs = []
    for rid, cs in by_rid.items():
        head = ' '.join(' '.join(x['text'] for x in cs[:4]).split()[:1200])
        for k, c in enumerate(cs):
            if c['cid'] in done:
                continue
            doc = (f"Title: {title.get(rid, '')}\n\nBeginning of the document:\n{head}\n\n[...]\n\n"
                   + (f"Text just before the chunk:\n{cs[k - 1]['text']}\n\n" if k > 0 else '')
                   + f"{c['text']}\n\n"
                   + (f"Text just after the chunk:\n{cs[k + 1]['text']}" if k + 1 < len(cs) else ''))
            reqs.append(Request(custom_id=c['cid'], params=MessageCreateParamsNonStreaming(
                model=MODEL, max_tokens=250, messages=[{'role': 'user', 'content': PROMPT.format(doc=doc, chunk=c['text'])}])))
    jobs = []
    for p in range(0, len(reqs), PART):
        jobs.append(client.messages.batches.create(requests=reqs[p:p + PART]).id)
        print('submitted', len(reqs[p:p + PART]), jobs[-1])
    json.dump({'jobs': jobs, 'n': len(reqs)}, open(META, 'w'))

elif CMD == 'status':
    for j in json.load(open(META))['jobs']:
        b = client.messages.batches.retrieve(j); print(j, b.processing_status, b.request_counts)

elif CMD == 'collect':
    done = {json.loads(l)['cid'] for l in open(OUT)} if os.path.exists(OUT) else set()
    n = tin = tout = 0
    with open(OUT, 'a', encoding='utf-8') as f:
        for j in json.load(open(META))['jobs']:
            assert client.messages.batches.retrieve(j).processing_status == 'ended', j
            for r in client.messages.batches.results(j):
                if r.custom_id in done or r.result.type != 'succeeded':
                    continue
                m = r.result.message
                f.write(json.dumps({'cid': r.custom_id, 'context': ''.join(b.text for b in m.content if b.type == 'text').strip()},
                                   ensure_ascii=False) + '\n')
                n += 1; tin += m.usage.input_tokens; tout += m.usage.output_tokens
    print('collected', n, 'contexts; tokens in', tin, 'out', tout)

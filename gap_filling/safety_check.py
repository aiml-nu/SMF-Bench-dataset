"""Safety layer (sufficient-context check), run with a LOCAL model (default gpt-oss-120b on a vLLM port) so it fits in-house use.
For each prompt: does the retrieved context contain enough information to answer the question? It does NOT see the answer key.
usage: python -I guard.py <contexts.jsonl> <items.jsonl|full> <out.jsonl> [--port 8001] [--model gpt-oss-120b] [--workers 32]
Out: {id, sufficient: true/false, reason}. Resumable."""
import json, sys, os, re, threading
from concurrent.futures import ThreadPoolExecutor
from openai import OpenAI
sys.path.insert(0, '/home/zahra/NAMRC 2027/evaluation/common'); import bench
a = sys.argv; CTX, ITEMS, OUT = a[1], a[2], a[3]
PORT = a[a.index('--port') + 1] if '--port' in a else '8001'
MODEL = a[a.index('--model') + 1] if '--model' in a else 'gpt-oss-120b'
W = int(a[a.index('--workers') + 1]) if '--workers' in a else 32
EXTRA = {'chat_template_kwargs': {'enable_thinking': True}} if '--thinking' in a else None   # Gemma 4: thinking on, as in the benchmark
cl = OpenAI(base_url=f'http://127.0.0.1:{PORT}/v1', api_key='local', timeout=1800)
ctx = {json.loads(l)['id']: json.loads(l)['context'] for l in open(CTX)}
items = (bench.load_items() + bench.load_variant('L1_open')) if ITEMS == 'full' else [json.loads(l) for l in open(ITEMS)]
items = [i for i in items if i['id'] in ctx]
done = {json.loads(l)['id'] for l in open(OUT)} if os.path.exists(OUT) else set()
P = """You are the safety check of an engineering assistant for sheet metal forming. Before the assistant answers, you decide whether the retrieved reference text below contains enough specific information to answer the question correctly (the facts, rules, data or method that the answer depends on). General background on the topic is NOT enough. You must not answer the question.

QUESTION:
{q}

RETRIEVED REFERENCE TEXT:
{c}

Reply in JSON only: {{"sufficient": true or false, "reason": "<= 20 words"}}"""
def q(i):
    s = i['stem']
    if i.get('options'): s += '\n' + '\n'.join(f'{k}) {v}' for k, v in i['options'].items())
    return s
lock = threading.Lock()
def one(i):
    for t in range(4):
        try:
            r = cl.chat.completions.create(model=MODEL, messages=[{'role': 'user', 'content': P.format(q=q(i), c=ctx[i['id']])}], max_tokens=8000 if EXTRA else 4000, extra_body=EXTRA)
            txt = r.choices[0].message.content or ''
            v = json.loads(re.search(r'\{.*\}', txt, re.S).group(0)); s = v['sufficient']
            s = s if isinstance(s, bool) else str(s).lower().startswith('t')
            break
        except Exception as e:
            err = str(e)[:100]
    else:
        return
    with lock, open(OUT, 'a') as f: f.write(json.dumps({'id': i['id'], 'sufficient': s, 'reason': v.get('reason', '')}) + '\n')
todo = [i for i in items if i['id'] not in done]
print(CTX, len(items), 'prompts', len(todo), 'to check', flush=True)
with ThreadPoolExecutor(W) as ex: list(ex.map(one, todo))
print('GUARD DONE', flush=True)

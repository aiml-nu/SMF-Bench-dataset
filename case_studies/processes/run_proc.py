"""Deep-drawing case study: a model plans the production of a cylindrical cup (3 cups, see cases.json / key.py).

    ~/smfvenv/bin/python -I run_case.py items                       # writes items.jsonl (for RAG retrieval)
    ~/smfvenv/bin/python -I run_case.py run <model> closed|rag|okf|okf2|hybrid [--reps 3] [--port 8001] [--no-thinking --tag -nothink]

Providers by model name: claude-* (Anthropic), gemini-* (Google), gpt-6* (OpenAI Responses API), anything else = local
vLLM on --port (same settings as run_open.py: model defaults; --thinking for gemma, --max-tokens 16000 for gpt-oss).
Same system prompts as the benchmark (bench.SYSTEM / SYSTEM_KB); RAG / OKF context from rag|okf/retrieval/case_dd.jsonl
(same retrieve.py and 2,000-word budget as the benchmark). --no-thinking = fine-tune comparison (thinking OFF, as in
training); --tag is appended to the output folder name (e.g. qwen3.8-27b-nothink).
Output: runs/<model><tag>/<cond>/responses.jsonl (id = case|rep). Resumable.
"""
import sys, os, json, time, threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '/home/zahra/NAMRC 2027/evaluation/common')
import bench
from dotenv import dotenv_values

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from proc_key import CASES, prompt

if sys.argv[1] == 'items':
    with open(os.path.join(HERE, 'items.jsonl'), 'w') as f:
        for k in CASES:
            f.write(json.dumps({'id': k, 'level': 4, 'stem': prompt(k)}) + '\n')
    print('wrote', len(CASES), 'items'); sys.exit()

MODEL, COND = sys.argv[2], sys.argv[3]
a = sys.argv
REPS = int(a[a.index('--reps') + 1]) if '--reps' in a else 3
PORT = int(a[a.index('--port') + 1]) if '--port' in a else 8001
MAXTOK = int(a[a.index('--max-tokens') + 1]) if '--max-tokens' in a else 32768   # local models (benchmark: gpt-oss 16000)
TAG = a[a.index('--tag') + 1] if '--tag' in a else ''
OUT = os.path.join(HERE, 'runs', MODEL + TAG, COND); os.makedirs(OUT, exist_ok=True)
out = os.path.join(OUT, 'responses.jsonl')
RETR = {'rag': 'rag/retrieval/case_proc', 'okf': 'okf/retrieval/case_proc',
        'okf2': 'okf/retrieval/case_dd_pp350',
        'hybrid': 'hybrid/retrieval/case_dd',
        'newrag': 'crag/retrieval/case_proc'}
RETR['crgap'] = 'new_refs/kb/case_gap'   # CR-RAG over old KB + agent-added refs (retrieve_gap.py crag_rr --add-all), 2026-12-04   # New RAG (contextual labels + reranking), 2026-12-04   # hybrid = 700 words OKF (pp350) + 1,300 words RAG, as the benchmark hybrid; okf2 = best sections, max 350 words per page (retrieve.py --per-page 350)
ctx = {r['id']: r['context'] for r in map(json.loads, open(f'/home/zahra/smf_kb/{RETR[COND]}.jsonl'))} if COND != 'closed' else {}
system = bench.SYSTEM_KB if COND != 'closed' else bench.SYSTEM
env = dotenv_values('/home/zahra/NAMRC 2027/pipeline/.env')

if MODEL.startswith('claude'):
    import anthropic
    ws = env.get('ANTHROPIC_WORKSPACE_ID')
    client = anthropic.Anthropic(api_key=env['ANTHROPIC_API_KEY'], default_headers={'anthropic-workspace-id': ws} if ws else None)

    def call(p):
        mt = MAXTOK if '--max-tokens' in a else 16000   # 2026-12-07: larger limit only for re-asking cut-off answers
        with client.messages.stream(model=MODEL, max_tokens=mt, system=system, messages=[{'role': 'user', 'content': p}]) as st:
            r = st.get_final_message()
        return ''.join(b.text for b in r.content if b.type == 'text'), r.stop_reason, r.model
elif MODEL.startswith('gemini'):
    from google import genai
    from google.genai import types
    client = genai.Client(api_key=env['GEMINI_API_KEY'])
    cfg = types.GenerateContentConfig(system_instruction=system)

    def call(p):
        r = client.models.generate_content(model=MODEL, contents=p, config=cfg)
        return r.text, str(r.candidates[0].finish_reason), r.model_version
elif MODEL.startswith('gpt-6'):
    from openai import OpenAI
    client = OpenAI(api_key=env['OPENAI_API_KEY'])

    def call(p):
        r = client.responses.create(model=MODEL, instructions=system, input=p, store=False)
        return r.output_text, r.status, r.model
else:
    from openai import OpenAI
    client = OpenAI(base_url=f'http://127.0.0.1:{PORT}/v1', api_key='local', timeout=3600)
    extra = {'chat_template_kwargs': {'thinking': True, 'enable_thinking': True}} if '--thinking' in a else None
    if '--no-thinking' in a:
        extra = {'chat_template_kwargs': {'enable_thinking': False}}

    def call(p):
        r = client.chat.completions.create(model=MODEL, max_tokens=MAXTOK, extra_body=extra,
                                           messages=[{'role': 'system', 'content': system}, {'role': 'user', 'content': p}])
        m = r.choices[0].message; rs = getattr(m, 'reasoning_content', None) or getattr(m, 'reasoning', None) or ''
        return m.content, r.choices[0].finish_reason, {'model': MODEL, 'reasoning_chars': len(rs), 'reasoning_tail': rs[-600:]}

done = {json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set()
todo = [(k, n) for k in CASES for n in range(REPS) if f'{k}|{n}' not in done]
lock = threading.Lock()


def run(kn):
    k, n = kn
    # same layout as bench.build_prompt_kb
    p = prompt(k) if COND == 'closed' else f"Reference material:\n\n{ctx[k]}\n\n---\n\nQuestion:\n{prompt(k)}"
    err = None
    for attempt in range(6):
        try:
            t0 = time.time(); text, fin, ver = call(p)
            rec = {'id': f'{k}|{n}', 'case': k, 'rep': n, 'response': text, 'finish_reason': fin,
                   'model_version': ver, 'seconds': round(time.time() - t0, 1)}
            break
        except Exception as e:
            err = str(e)[:300]; time.sleep(min(60, 3 * 2 ** attempt))
    else:
        rec = {'id': f'{k}|{n}', 'case': k, 'rep': n, 'response': None, 'error': err}
    with lock, open(out, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')


print(MODEL, COND, len(todo), 'to run', flush=True)
with ThreadPoolExecutor(9) as ex:
    list(ex.map(run, todo))
print('finished', MODEL, COND)

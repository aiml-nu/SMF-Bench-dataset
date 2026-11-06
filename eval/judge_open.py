"""Grade open-form answers (L1_open) with an LLM judge (default: gemini-4-argon; Argon is the only judge used in the paper).

usage: python -I judge_open.py <responses.jsonl> [--judge gemini-4-argon] [--workers 6]
Writes judge_<judge>.jsonl and judge_<judge>_summary.json next to the responses (resumable).
"""
import sys, os, json, re, time, threading, collections
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench
from dotenv import dotenv_values

RESP = sys.argv[1]
JUDGE = sys.argv[sys.argv.index('--judge') + 1] if '--judge' in sys.argv else 'gemini-4-argon'
WORKERS = int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 6
env = dotenv_values(os.path.join(bench.ROOT, 'pipeline', '.env'))
# Prefer a workspace-scoped API key (sk-ant-api...) under any variable name; else the named key + workspace id.
if JUDGE.startswith('gemini'):
    from google import genai
    from google.genai import types
    gclient = genai.Client(api_key=env['GEMINI_API_KEY'])
else:
    import anthropic
    vals = [v for v in env.values() if v]
    api = [v for v in vals if v.startswith('sk-ant-api')]
    key = api[0] if api else next(v for v in vals if v.startswith('sk-ant-'))
    ws = None if api else next((v for v in vals if v.startswith('wrkspc_')), None)
    client = anthropic.Anthropic(api_key=key, default_headers={'anthropic-workspace-id': ws} if ws else None)


def ask_judge(p):
    """Return (text, tokens_in, tokens_out)."""
    if JUDGE.startswith('gemini'):
        r = gclient.models.generate_content(model=JUDGE, contents=p,
                                            config=types.GenerateContentConfig(response_mime_type='application/json'))
        u = r.usage_metadata
        return r.text, u.prompt_token_count, (u.candidates_token_count or 0) + (u.thoughts_token_count or 0)
    m = client.messages.create(model=JUDGE, max_tokens=300, messages=[{'role': 'user', 'content': p}])
    return m.content[0].text, m.usage.input_tokens, m.usage.output_tokens

items = {i['id']: i for i in bench.load_variant('L1_open')}
resp = [json.loads(l) for l in open(RESP, encoding='utf-8') if l.strip()]
d = os.path.dirname(RESP)
out = os.path.join(d, f'judge_{JUDGE}.jsonl')
done = {json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set()
lock = threading.Lock()

PROMPT = """You are grading a short exam answer on sheet metal forming against a reference answer.

Question:
{stem}

Reference answer (correct):
{ref}

Common wrong answers (incorrect):
{wrong}
{note}
Student answer:
{ans}

Grade CORRECT if the student answer states the key idea of the reference answer (wording may differ; extra correct detail is fine) and does not commit to one of the wrong answers or contradict the reference. Grade INCORRECT if it misses the key idea, gives a different or wrong main answer, contradicts the reference, or hedges between alternatives without committing.

Reply in JSON only: {{"verdict": "CORRECT" or "INCORRECT", "reason": "<= 25 words"}}"""


def grade(r):
    i = items[r['id']]
    note = f"\nGrading note: {i['grading_note']}\n" if i.get('grading_note') else ''
    p = PROMPT.format(stem=i['stem'], ref=i['reference_answer'], wrong='\n'.join('- ' + w for w in i['wrong_answers']),
                      note=note, ans=r.get('response') or '(no answer)')
    for a in range(6):
        try:
            t, tin, tout = ask_judge(p)
            j = json.loads(re.search(r'\{.*\}', t, re.S).group(0))
            v = j['verdict'].strip().upper()
            rec = {'id': r['id'], 'correct': int(v == 'CORRECT'), 'verdict': v, 'reason': j.get('reason'),
                   'judge': JUDGE, 'tokens_in': tin, 'tokens_out': tout}
            break
        except Exception as e:
            err = str(e)[:300]
            time.sleep(min(60, 2 ** a * 3))
    else:
        rec = {'id': r['id'], 'correct': None, 'error': err, 'judge': JUDGE}
    with lock:
        with open(out, 'a', encoding='utf-8') as f:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')


todo = [r for r in resp if r['id'] not in done]
print(f'{RESP}: {len(resp)} answers, {len(todo)} to grade with {JUDGE}')
with ThreadPoolExecutor(WORKERS) as ex:
    list(ex.map(grade, todo))

J = {}
for l in open(out):
    x = json.loads(l)
    J[x['id']] = x
G = [x for x in J.values() if x.get('correct') is not None]
summ = {'judge': JUDGE, 'n': len(resp), 'graded': len(G), 'errors': len(resp) - len(G),
        'accuracy': round(sum(x['correct'] for x in G) / len(G), 3) if G else None, 'by_category': {}}
by = collections.defaultdict(list)
for x in G:
    by[items[x['id']]['category']].append(x['correct'])
summ['by_category'] = {k: f'{sum(v)}/{len(v)} = {sum(v) / len(v):.0%}' for k, v in sorted(by.items(), key=lambda kv: sum(kv[1]) / len(kv[1]))}
json.dump(summ, open(os.path.join(d, f'judge_{JUDGE}_summary.json'), 'w'), indent=1)
print(json.dumps(summ, indent=1))

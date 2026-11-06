"""Grade L4 open answers against their 4 key points with an LLM judge (gemini-4-argon; the only judge in the paper).

Each key point is scored 1 (covered), 0.5 (partly) or 0 (missing); the item score is their mean.
The judge also flags factually wrong claims (major = would mislead an engineer).

usage: python -I judge_l4.py <responses.jsonl> [--judge gemini-4-argon] [--workers 6]
Writes judge_l4_<judge>.jsonl and judge_l4_<judge>_summary.json next to the responses (resumable).
Batch mode (half price, same prompt and parsing): judge_l4_batch.py.
"""
import sys, os, json, re, time, threading, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench

PROMPT = """You are an expert examiner in sheet metal forming, grading an open exam answer with a fixed rubric.

Question:
{stem}

Reference answer (for context):
{ref}

Rubric — the 4 key points a full answer must make:
{kps}

Student answer:
{ans}

For EACH key point decide:
- 1   = the answer clearly states this point (any wording; the same idea and the same direction of effect).
- 0.5 = the answer states it only partly or vaguely (right idea but missing the essential condition or reason).
- 0   = missing, or the answer states the opposite.
Judge the ideas, not the wording. Do not give credit for points that are only implied by general statements.
Then list any factually WRONG claims in the answer (not omissions). Mark "major" if it would mislead an engineer.

Reply in JSON only:
{{"kp": [s1, s2, s3, s4], "kp_reasons": ["<=15 words", "...", "...", "..."], "wrong_claims": [{{"claim": "<=20 words", "severity": "major"|"minor"}}]}}"""


def l4_items():
    return {i['id']: i for i in bench.load_items() if i['level'] == 4}


def build_prompt(i, r):
    return PROMPT.format(stem=i['stem'], ref=i['reference_answer'],
                         kps='\n'.join(f'{n}. {k}' for n, k in enumerate(i['key_points'], 1)),
                         ans=r.get('response') or '(no answer)')


def parse(rid, text, judge, tin, tout):
    """Judge reply text -> graded record (raises on malformed output)."""
    j = json.loads(re.search(r'\{.*\}', text, re.S).group(0))
    kp = [float(x) for x in j['kp']]
    assert len(kp) == 4 and all(x in (0, 0.5, 1) for x in kp)
    wc = j.get('wrong_claims') or []
    return {'id': rid, 'score': sum(kp) / 4, 'kp': kp, 'kp_reasons': j.get('kp_reasons'),
            'wrong_claims': wc, 'major_error': int(any(w.get('severity') == 'major' for w in wc)),
            'judge': judge, 'tokens_in': tin, 'tokens_out': tout}


def summarize(out, n_resp, items, judge):
    J = {}
    for l in open(out):
        x = json.loads(l)
        J[x['id']] = x
    G = [x for x in J.values() if x.get('score') is not None]
    mean = lambda v: round(sum(v) / len(v), 3) if v else None
    summ = {'judge': judge, 'n': n_resp, 'graded': len(G), 'errors': n_resp - len(G),
            'kp_coverage': mean([x['score'] for x in G]),
            'all_4_points': mean([int(x['score'] == 1) for x in G]),
            'major_error_rate': mean([x['major_error'] for x in G]),
            'by_type': {}, 'by_category': {}}
    for key, f in (('by_type', lambda i: i['type']), ('by_category', lambda i: i['category'])):
        by = collections.defaultdict(list)
        for x in G:
            by[f(items[x['id']])].append(x['score'])
        summ[key] = {k: f'{mean(v):.0%} (n={len(v)})' for k, v in sorted(by.items(), key=lambda kv: mean(kv[1]))}
    json.dump(summ, open(out.replace('.jsonl', '_summary.json'), 'w'), indent=1)
    return summ


if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    from dotenv import dotenv_values
    from google import genai
    from google.genai import types

    RESP = sys.argv[1]
    JUDGE = sys.argv[sys.argv.index('--judge') + 1] if '--judge' in sys.argv else 'gemini-4-argon'
    WORKERS = int(sys.argv[sys.argv.index('--workers') + 1]) if '--workers' in sys.argv else 6
    gclient = genai.Client(api_key=dotenv_values(os.path.join(bench.ROOT, 'pipeline', '.env'))['GEMINI_API_KEY'])
    items = l4_items()
    resp = [json.loads(l) for l in open(RESP, encoding='utf-8') if l.strip()]
    out = os.path.join(os.path.dirname(RESP), f'judge_l4_{JUDGE}.jsonl')
    done = {json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set()
    lock = threading.Lock()

    def grade(r):
        p = build_prompt(items[r['id']], r)
        for a in range(6):
            try:
                g = gclient.models.generate_content(model=JUDGE, contents=p,
                                                    config=types.GenerateContentConfig(response_mime_type='application/json'))
                u = g.usage_metadata
                rec = parse(r['id'], g.text, JUDGE, u.prompt_token_count,
                            (u.candidates_token_count or 0) + (u.thoughts_token_count or 0))
                break
            except Exception as e:
                err = str(e)[:300]
                time.sleep(min(60, 2 ** a * 3))
        else:
            rec = {'id': r['id'], 'score': None, 'error': err, 'judge': JUDGE}
        with lock:
            with open(out, 'a', encoding='utf-8') as f:
                f.write(json.dumps(rec, ensure_ascii=False) + '\n')

    todo = [r for r in resp if r['id'] not in done]
    print(f'{RESP}: {len(resp)} answers, {len(todo)} to grade with {JUDGE}')
    with ThreadPoolExecutor(WORKERS) as ex:
        list(ex.map(grade, todo))
    print(json.dumps(summarize(out, len(resp), items, JUDGE), indent=1))

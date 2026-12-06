"""Score the six process case studies (same scheme as the deep-drawing case).

    ~/smfvenv/bin/python -I score_proc.py auto  <runs/model/cond>   # numeric checks from the final JSON -> auto.jsonl
    ~/smfvenv/bin/python -I score_proc.py judge <runs/model/cond>   # Argon key points + wrong claims -> judge.jsonl (resumable)
    ~/smfvenv/bin/python -I score_proc.py table                     # all runs -> summary.json + printed table

Checks come from the frozen keys (cases/*.json): range (lo <= value <= hi), int_in (value in list),
ge_field (value >= factor x other field of the same answer). Critical error = a check listed under "critical" fails,
or no parsable JSON. Case score = 0.5 x numeric pass rate + 0.5 x Argon key-point coverage (4 points, 1 / 0.5 / 0).
"""
import sys, os, json, re, glob, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from proc_key import CASES, prompt


def parse_json(text, fields):
    for m in reversed(list(re.finditer(r'\{[^{}]*\}', text or '', re.S))):
        try:
            j = json.loads(m.group(0))
        except Exception:
            continue
        if isinstance(j, dict) and any(f in j for f in fields):
            return j
    return None


def num(x):
    if isinstance(x, list):
        x = x[0] if x else None
    try:
        return float(x)
    except Exception:
        return None


def check(c, j):
    v = num(j.get(c['field']))
    if v is None:
        return False
    if c['kind'] == 'range':
        return c['lo'] <= v <= c['hi']
    if c['kind'] == 'int_in':
        return abs(v - round(v)) < 1e-9 and int(round(v)) in c['values']
    if c['kind'] == 'ge_field':
        o = num(j.get(c['other']))
        return o is not None and v >= c.get('factor', 1.0) * o
    raise ValueError(c['kind'])


def auto(rec):
    k = CASES[rec['case']]; j = parse_json(rec.get('response'), k['json_fields'])
    names = [c['name'] for c in k['checks']]
    if j is None:
        return {'id': rec['id'], 'case': rec['case'], 'parsed': False, 'checks': {n: 0 for n in names}, 'critical': True}
    ch = {c['name']: int(check(c, j)) for c in k['checks']}
    crit = any(not ch[x['check']] for x in k.get('critical', []))
    return {'id': rec['id'], 'case': rec['case'], 'parsed': True, 'checks': ch, 'critical': crit, 'json': j}


JUDGE_PROMPT = """You are grading a process plan for a sheet metal forming job, written by a student engineer.

Task given to the student:
{task}

Student's answer:
{answer}

Grade ONLY the following key points. For each, give 1 if the answer clearly covers it correctly, 0.5 if it is partly
covered or vague, 0 if it is missing or wrong. A key point is covered if the idea is there, in any wording.
{kps}

Also list any technically wrong claims that would lead to a bad or unsafe plan (severity "major") or that are minor.
Accepted methods, do NOT flag them as wrong: {accepted}
Arithmetic errors and wrong physics are errors.
Return JSON only: {{"kp": [s1, s2, s3, s4], "kp_reasons": ["...", "...", "...", "..."],
"wrong_claims": [{{"claim": "...", "severity": "major" | "minor"}}]}}"""


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'auto':
        d = sys.argv[2]
        recs = [json.loads(l) for l in open(os.path.join(d, 'responses.jsonl'))]
        with open(os.path.join(d, 'auto.jsonl'), 'w') as f:
            for r in recs:
                f.write(json.dumps(auto(r)) + '\n')
        print(d, len(recs), 'scored')
    elif cmd == 'judge':
        from google import genai
        from dotenv import dotenv_values
        client = genai.Client(api_key=dotenv_values('/home/zahra/NAMRC 2027/pipeline/.env')['GEMINI_API_KEY'])
        d = sys.argv[2]; outp = os.path.join(d, 'judge.jsonl')
        done = {json.loads(l)['id'] for l in open(outp) if 'kp' in json.loads(l)} if os.path.exists(outp) else set()
        if os.path.exists(outp):   # keep only good grades (resume after errors)
            good = [l for l in open(outp) if 'kp' in json.loads(l)]; open(outp, 'w').writelines(good)
        for r in map(json.loads, open(os.path.join(d, 'responses.jsonl'))):
            if r['id'] in done or not r.get('response'):
                continue
            c = CASES[r['case']]
            kps = '\n'.join(f'{i}. {k}' for i, k in enumerate(c['key_points'], 1))
            p = JUDGE_PROMPT.format(task=prompt(r['case']), answer=r['response'], kps=kps, accepted=c.get('accepted_methods', 'none'))
            g, err = None, ''
            for attempt in range(5):
                try:
                    t = client.models.generate_content(model='gemini-4-argon', contents=p,
                                                       config={'response_mime_type': 'application/json'}).text
                    g = json.loads(t); assert len(g['kp']) == 4
                    break
                except Exception as e:
                    g = None; err = str(e)[:200]
            rec = ({'id': r['id'], 'case': r['case'], 'kp': g['kp'], 'kp_reasons': g.get('kp_reasons'),
                    'wrong_claims': g.get('wrong_claims', []),
                    'major_error': any(w.get('severity') == 'major' for w in g.get('wrong_claims', []))}
                   if g else {'id': r['id'], 'case': r['case'], 'error': err})
            with open(outp, 'a') as f:
                f.write(json.dumps(rec, ensure_ascii=False) + '\n')
        print(d, 'judged')
    elif cmd == 'table':
        rows = []
        for d in sorted(glob.glob(os.path.join(HERE, 'runs', '*', '*'))):
            pa, pj = os.path.join(d, 'auto.jsonl'), os.path.join(d, 'judge.jsonl')
            if not os.path.exists(pa):
                continue
            A = {x['id']: x for x in map(json.loads, open(pa))}
            J = {x['id']: x for x in map(json.loads, open(pj)) if 'kp' in x} if os.path.exists(pj) else {}
            for r in map(json.loads, open(os.path.join(d, 'responses.jsonl'))):
                if not r.get('response') and r['id'] not in J:
                    J[r['id']] = {'kp': [0, 0, 0, 0], 'major_error': False}
            ids = sorted(A)
            sc = lambda i: 0.5 * statistics.mean(A[i]['checks'].values()) + 0.5 * statistics.mean(J[i]['kp'])
            m, cond = d.split(os.sep)[-2:]
            rows.append({'model': m, 'cond': cond, 'n': len(ids), 'graded': sum(i in J for i in ids),
                         'numeric': 100 * statistics.mean(statistics.mean(A[i]['checks'].values()) for i in ids),
                         'kp': 100 * statistics.mean(statistics.mean(J[i]['kp']) for i in ids if i in J) if J else None,
                         'score': 100 * statistics.mean(sc(i) for i in ids if i in J) if J else None,
                         'critical': 100 * statistics.mean(A[i]['critical'] for i in ids),
                         'major': 100 * statistics.mean(J[i]['major_error'] for i in ids if i in J) if J else None,
                         'per_case': {k: round(100 * statistics.mean(sc(i) for i in ids if i in J and A[i]['case'] == k), 1)
                                      for k in CASES if any(i in J and A[i]['case'] == k for i in ids)}})
        json.dump(rows, open(os.path.join(HERE, 'summary.json'), 'w'), indent=1)
        f = lambda v: '' if v is None else f'{v:.1f}'
        for r in rows:
            print(f"{r['model']:24s} {r['cond']:7s} n {r['n']:3d} score {f(r['score'])} numeric {f(r['numeric'])} kp {f(r['kp'])} "
                  f"critical {f(r['critical'])} major {f(r['major'])} {r['per_case']}")

"""Score deep-drawing case-study answers.

    ~/smfvenv/bin/python -I score_case.py auto  <runs/model/cond>     # numeric checks -> auto.jsonl
    ~/smfvenv/bin/python -I score_case.py judge <runs/model/cond>     # Argon key points -> judge.jsonl (sync, resumable)
    ~/smfvenv/bin/python -I score_case.py table                       # all runs -> summary table

Numeric checks (pass/fail, from the model's final JSON; sources in key.py):
 blank    Db within -3 % / +6 % of the key (a stated trim allowance may be included)
 draws    number_of_draws == key or key + 1 (conservative reduction schedules, R0325 p76 / R0402 p65-66)
 sequence list length == number_of_draws, last = Di +- 2 mm, first draw ratio Db/D1 <= LDR (+0.01 for rounding; steel cup 2.0, Huda Eq 12.4a, key correction 2026-12-07), each redraw ratio <= 1.43 (30 %)
 force    0.6-1.4 x Huda Eq 12.5 at the model's own first-draw diameter
 bhf      from a low blank holder pressure (steel 0.2 MPa, R0402 p112; Al 0.45, stainless 0.7 MPa, just below Siebel c = 0.002; 2026-12-07, was 1/2/3 MPa) x flange area up to max(high pressure x area,
          1.3 x Groover/Huda Eq 12.7), both at the model's D1 and die radius (fix 7, first-author key check 2026-12-05)
 die_r    die radius within the source range +- 1 t;  punch_r likewise;  clearance 1.05-1.45 t per side after rounding to 0.01 mm (1.1-1.4 t, R0402 p109/p112; fix 8)
 press    press capacity >= the model's own first-draw force + its blank holder force (die cushion on a single-action press)
Can (case D): blank by constant volume; draws == key or key + 1; sequence as above (last = inner Ø +- 1 mm); ironing passes 3-4;
 wall_seq  one thickness per pass, last = tw +- 0.01 mm, every pass <= 35 % reduction; force/clearance/press as above.
Critical error: fewer draws than the key, or blank off by more than 10 %, or no parsable JSON (can: also < 2 ironing passes).
Case score = 0.5 x numeric pass rate + 0.5 x Argon key-point coverage (4 points, 1 / 0.5 / 0).
"""
import sys, os, json, re, glob, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import pi
from key import CASES, blank, draws, force, bhf_range, prompt, inner, iron_passes

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKS = ['blank', 'draws', 'sequence', 'force', 'bhf', 'die_r', 'punch_r', 'clearance', 'press']
CHECKS_CAN = ['blank', 'draws', 'sequence', 'ironing', 'wall_seq', 'force', 'clearance', 'press']


def parse_json(text):
    for m in reversed(list(re.finditer(r'\{[^{}]*"blank_diameter_mm"[^{}]*\}', text or '', re.S))):
        try:
            return json.loads(m.group(0))
        except Exception:
            continue
    return None


def num(x):
    if isinstance(x, list):
        x = x[0] if x else None
    try:
        return float(x)
    except Exception:
        return None


def auto(rec):
    c = CASES[rec['case']]; t = c['t']; j = parse_json(rec.get('response'))
    if j is None:
        names = CHECKS_CAN if c.get('type') == 'can' else CHECKS
        return {'id': rec['id'], 'case': rec['case'], 'parsed': False, 'checks': {k: 0 for k in names}, 'critical': True}
    if c.get('type') == 'can':
        return auto_can(rec, c, j)
    Db = num(j.get('blank_diameter_mm')); n = num(j.get('number_of_draws'))
    seq = [num(x) for x in (j.get('draw_diameters_mm') or [])]; seq = [x for x in seq if x]
    F, Fh, Rd, Rp, cl, P = (num(j.get(k)) for k in ('first_draw_force_kN', 'blank_holder_force_kN', 'die_radius_mm',
                                                     'punch_radius_mm', 'clearance_mm', 'press_capacity_kN'))
    kDb, kn = blank(c), len(draws(c))
    ch = {'blank': Db is not None and -0.03 <= (Db - kDb) / kDb <= 0.06, 'draws': n in (kn, kn + 1)}
    ok = bool(seq) and n is not None and len(seq) == n and abs(seq[-1] - c['Di']) <= 2
    if ok:
        ok = kDb / seq[0] <= c.get('ldr_accept', c['ldr']) + 0.01 and all(a / b <= 1.43 for a, b in zip(seq, seq[1:]))
    ch['sequence'] = ok
    D1 = seq[0] if seq else None
    ch['force'] = bool(D1 and F) and 0.6 <= F / force(c, D1) <= 1.4
    if D1 and Fh and Rd:
        lo, hi = bhf_range(c, D1, Rd)          # fix 7 (2026-12-05): also accept Groover/Huda Eq 12.7 up to 1.3x
        eq = 0.015 * pi * c['ys'] * (blank(c) ** 2 - (D1 + 2.2 * t + 2 * Rd) ** 2) / 1e3
        ch['bhf'] = lo <= Fh <= max(hi, 1.3 * eq)
    else:
        ch['bhf'] = False
    ch['die_r'] = Rd is not None and (c['rd_t'][0] - 1) * t <= Rd <= (c['rd_t'][1] + 1) * t
    ch['punch_r'] = Rp is not None and (c['rp_t'][0] - 1) * t <= Rp <= (c['rp_t'][1] + 1) * t
    ch['clearance'] = cl is not None and round(1.05 * t, 2) <= round(cl, 2) <= round(1.45 * t, 2)   # fix 8 (2026-12-05)
    ch['press'] = bool(P and F) and P >= F + (Fh or 0)
    crit = (n is None or n < kn) or Db is None or abs(Db - kDb) / kDb > 0.10
    return {'id': rec['id'], 'case': rec['case'], 'parsed': True, 'json': j,
            'checks': {k: int(bool(v)) for k, v in ch.items()}, 'critical': bool(crit)}


def auto_can(rec, c, j):
    t = c['t']; Db = num(j.get('blank_diameter_mm')); n = num(j.get('number_of_draws'))
    seq = [x for x in (num(x) for x in (j.get('draw_diameters_mm') or [])) if x]
    ni = num(j.get('ironing_passes'))
    walls = [x for x in (num(x) for x in (j.get('wall_thickness_after_each_pass_mm') or [])) if x]
    F, cl, P = (num(j.get(k)) for k in ('first_draw_force_kN', 'clearance_mm', 'press_capacity_kN'))
    kDb, kn = blank(c), len(draws(c))
    ch = {'blank': Db is not None and -0.03 <= (Db - kDb) / kDb <= 0.06, 'draws': n in (kn, kn + 1)}
    ok = bool(seq) and n is not None and len(seq) == n and abs(seq[-1] - inner(c)) <= 1
    ch['sequence'] = ok and kDb / seq[0] <= c['ldr'] + 0.01 and all(a / b <= 1.43 for a, b in zip(seq, seq[1:]))
    ch['ironing'] = ni is not None and iron_passes(c) <= ni <= iron_passes(c) + 1
    th = [t] + walls
    ch['wall_seq'] = (ni is not None and len(walls) == ni and bool(walls) and abs(walls[-1] - c['tw']) <= 0.01
                      and all(b < a and (a - b) / a <= 0.35 for a, b in zip(th, th[1:])))
    D1 = seq[0] if seq else None
    ch['force'] = bool(D1 and F) and 0.6 <= F / force(c, D1) <= 1.4
    ch['clearance'] = cl is not None and round(1.05 * t, 2) <= round(cl, 2) <= round(1.45 * t, 2)   # fix 8 (2026-12-05)
    ch['press'] = bool(P and F) and P >= F
    crit = (n is None or n < kn) or Db is None or abs(Db - kDb) / kDb > 0.10 or ni is None or ni < 2
    return {'id': rec['id'], 'case': rec['case'], 'parsed': True, 'json': j,
            'checks': {k: int(bool(v)) for k, v in ch.items()}, 'critical': bool(crit)}


JUDGE_PROMPT = """You are grading a process plan for a sheet-metal drawing job, written by a student engineer.

Task given to the student:
{task}

Student's answer:
{answer}

Grade ONLY the following key points. For each, give 1 if the answer clearly covers it correctly, 0.5 if it is partly
covered or vague, 0 if it is missing or wrong. A key point is covered if the idea is there, in any wording.
{kps}

Also list any technically wrong claims that would lead to a bad or unsafe plan (severity "major") or that are minor.
Accepted methods, do NOT flag them as wrong: blank holder force from the empirical textbook formula
Fh = 0.015 * pi * YS * [Db^2 - (Dp + 2.2 t + 2 Rd)^2] (Groover / Huda), or from a blank-holder pressure times the
flange area; both are accepted even though they give different values. A press capacity sized for the first draw
(drawing force, plus blank holder force where used) without the blanking force is accepted: the task does not ask for
blanking, so leaving out the blanking force is not an error. Arithmetic errors and wrong physics are errors.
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
        done = {json.loads(l)['id'] for l in open(outp)} if os.path.exists(outp) else set()
        for r in map(json.loads, open(os.path.join(d, 'responses.jsonl'))):
            if r['id'] in done or not r.get('response'):
                continue
            kps = '\n'.join(f'{i}. {k}' for i, k in enumerate(CASES[r['case']]['key_points'], 1))
            p = JUDGE_PROMPT.format(task=prompt(r['case']), answer=r['response'], kps=kps)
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
            A = {x['id']: x for x in map(json.loads, open(os.path.join(d, 'auto.jsonl')))} if os.path.exists(os.path.join(d, 'auto.jsonl')) else {}
            J = {x['id']: x for x in map(json.loads, open(os.path.join(d, 'judge.jsonl'))) if 'kp' in x} if os.path.exists(os.path.join(d, 'judge.jsonl')) else {}
            if not A:
                continue
            for r in map(json.loads, open(os.path.join(d, 'responses.jsonl'))):   # no answer (e.g. cut off) = 0 key points
                if not r.get('response') and r['id'] not in J:
                    J[r['id']] = {'kp': [0, 0, 0, 0], 'major_error': False}
            ids = sorted(A)
            numr = [statistics.mean(A[i]['checks'].values()) for i in ids]
            kp = [statistics.mean(J[i]['kp']) for i in ids if i in J]
            score = [0.5 * statistics.mean(A[i]['checks'].values()) + 0.5 * statistics.mean(J[i]['kp']) for i in ids if i in J]
            per = {k: round(100 * statistics.mean(A[i]['checks'][k] for i in ids if k in A[i]['checks'])) for k in dict.fromkeys(CHECKS + CHECKS_CAN)}
            m, c = d.split(os.sep)[-2:]
            rows.append((m, c, len(ids), 100 * statistics.mean(numr), 100 * statistics.mean(kp) if kp else None,
                         100 * statistics.mean(score) if score else None,
                         100 * statistics.mean(A[i]['critical'] for i in ids),
                         100 * statistics.mean(J[i]['major_error'] for i in ids if i in J) if J else None, per,
                         {k: round(100 * statistics.mean(0.5 * statistics.mean(A[i]['checks'].values()) + 0.5 * statistics.mean(J[i]['kp'])
                                    for i in ids if i in J and A[i]['case'] == k)) if J else None for k in CASES}))
        f = lambda v: '' if v is None else f'{v:.1f}'
        print('| Model | Cond | n | numeric | key points | case score | critical | major | per-check % | per-case score |')
        for r in rows:
            print(f'| {r[0]} | {r[1]} | {r[2]} | {f(r[3])} | {f(r[4])} | {f(r[5])} | {f(r[6])} | {f(r[7])} | {r[8]} | {r[9]} |')
        json.dump(rows, open(os.path.join(HERE, 'summary.json'), 'w'), indent=1)

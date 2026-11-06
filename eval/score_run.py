"""Score a responses.jsonl (L1-L3 automatic; L4 left for the judge step).

usage: python -I score_run.py <path/to/responses.jsonl>
Writes scores.jsonl and summary.json next to it.
"""
import sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench

path = sys.argv[1]
d = os.path.dirname(path)
items = {i['id']: i for i in bench.load_items()}
resp = [json.loads(l) for l in open(path, encoding='utf-8')]
rows = []
for r in resp:
    i = items[r['id']]
    p = bench.parse(i, r.get('response'))
    s = bench.score(i, p)
    st = bench.score(i, bench.parse(i, r.get('response'), strict=True))['correct']
    rows.append({'id': r['id'], 'level': i['level'], 'category': i['category'], 'difficulty': i['difficulty'],
                 'pred': p if i['level'] != 4 else None, 'gold': i.get('answer'), **s, 'correct_strict': st,
                 'error': r.get('error')})
with open(os.path.join(d, 'scores.jsonl'), 'w') as f:
    for x in rows:
        f.write(json.dumps(x) + '\n')

summ = {'n': len(rows), 'api_errors': sum(1 for x in rows if x['error']),
        'tokens_in': sum(r.get('tokens_in') or 0 for r in resp),
        'tokens_out': sum(r.get('tokens_out') or 0 for r in resp),
        'tokens_thought': sum(r.get('tokens_thought') or 0 for r in resp), 'by_level': {}}
for lv in (1, 2, 3, 4):
    L = [x for x in rows if x['level'] == lv]
    if not L:
        continue
    e = {'n': len(L)}
    if lv < 4:
        e['accuracy'] = round(sum(x['correct'] for x in L) / len(L), 3)
        e['accuracy_strict'] = round(sum(x['correct_strict'] for x in L) / len(L), 3)   # old rule: 'Answer:' line required
        e['unparsed'] = sum(1 for x in L if not x.get('parsed'))
        if lv == 2:
            e['option_accuracy'] = round(sum(x['option_acc'] for x in L) / len(L), 3)
            # micro-averaged over all options: precision = picked options that are true, recall = true options picked
            # (an unparsed answer picks nothing)
            tp = sum(len(set(x['pred'] or []) & set(x['gold'])) for x in L)
            fp = sum(len(set(x['pred'] or []) - set(x['gold'])) for x in L)
            fn = sum(len(set(x['gold']) - set(x['pred'] or [])) for x in L)
            pr, rc = tp / max(tp + fp, 1), tp / max(tp + fn, 1)
            e.update(precision=round(pr, 3), recall=round(rc, 3), f1=round(2 * pr * rc / max(pr + rc, 1e-9), 3))
    else:
        e['note'] = 'needs judge'
    summ['by_level'][f'L{lv}'] = e
auto = [x for x in rows if x['level'] < 4]
summ['L1-L3_accuracy'] = round(sum(x['correct'] for x in auto) / len(auto), 3) if auto else None
json.dump(summ, open(os.path.join(d, 'summary.json'), 'w'), indent=1)
print(json.dumps(summ, indent=1))

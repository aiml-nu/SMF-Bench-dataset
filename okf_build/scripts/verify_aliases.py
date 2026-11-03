"""Second check of aliases.json: each variant -> canonical pair is judged again with both summaries; only pairs judged
the same concept are kept. Rejected pairs go to aliases_rejected.json. usage: python -I verify_aliases.py"""
import os, json, glob, re
from concurrent.futures import ThreadPoolExecutor
from dotenv import dotenv_values
import anthropic

KB = os.environ.get('SMF_KB', 'smf_kb')
PROJ = os.environ.get('SMF_PROJ', '.')
MODEL = 'claude-haiku-5-5'


def norm(name):
    n = re.sub(r'[\s_\-]+', ' ', name.lower().strip()).strip(' .')
    return re.sub(r'^(the|a|an) ', '', n)


summ = {}
for f in glob.glob(os.path.join(KB, 'okf', 'pass1', 'R*.jsonl')):
    for line in open(f):
        for c in json.loads(line)['concepts']:
            summ.setdefault(norm(c['name']), c['summary'][:200])
alias = json.load(open(os.path.join(KB, 'okf', 'aliases.json')))
pairs = sorted(alias.items())

env = [v for v in dotenv_values(os.path.join(PROJ, 'pipeline', '.env')).values() if v]
api = [v for v in env if v.startswith('sk-ant-api')]
key = api[0] if api else next(v for v in env if v.startswith('sk-ant-'))
ws = None if api else next((v for v in env if v.startswith('wrkspc_')), None)
client = anthropic.Anthropic(api_key=key, max_retries=6, default_headers={'anthropic-workspace-id': ws} if ws else None)
SYSTEM = """For each numbered pair of sheet metal forming concept names (with short summaries), answer true only if the
two names denote exactly the same concept (synonym, spelling or naming variant). Answer false if one is broader or
narrower than the other, if they are related but different (a process vs its product, a parameter vs a phenomenon,
a model vs a different model), or if unsure."""
SCHEMA = {'type': 'object', 'additionalProperties': False, 'required': ['same'],
          'properties': {'same': {'type': 'array', 'items': {'type': 'boolean'}}}}


def run(batch):
    txt = '\n'.join(f'{k + 1}. "{a}" ({summ.get(a, "")}) || "{b}" ({summ.get(b, "")})' for k, (a, b) in enumerate(batch))
    txt += f'\n\nReturn exactly {len(batch)} booleans in order.'
    for attempt in range(4):
        r = client.messages.create(model=MODEL, max_tokens=8000, system=SYSTEM,
                                   output_config={'effort': 'low', 'format': {'type': 'json_schema', 'schema': SCHEMA}},
                                   messages=[{'role': 'user', 'content': txt}])
        same = json.loads(next(b.text for b in r.content if b.type == 'text'))['same']
        if len(same) == len(batch):
            return same
    return [False] * len(batch)       # if the model never returns the right count, keep the names separate


B = 40
with ThreadPoolExecutor(8) as ex:
    verdicts = [v for vs in ex.map(run, [pairs[i:i + B] for i in range(0, len(pairs), B)]) for v in vs]
keep = {a: b for (a, b), v in zip(pairs, verdicts) if v}
rej = {a: b for (a, b), v in zip(pairs, verdicts) if not v}
os.rename(os.path.join(KB, 'okf', 'aliases.json'), os.path.join(KB, 'okf', 'aliases_unverified.json'))
json.dump(keep, open(os.path.join(KB, 'okf', 'aliases.json'), 'w'), indent=0, ensure_ascii=False, sort_keys=True)
json.dump(rej, open(os.path.join(KB, 'okf', 'aliases_rejected.json'), 'w'), indent=0, ensure_ascii=False, sort_keys=True)
print(len(keep), 'kept,', len(rej), 'rejected')

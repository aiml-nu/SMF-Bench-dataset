"""Between pass 1 and the bundle build: map variant concept names to one canonical name -> aliases.json.

Step 1 (rules): names equal after removing spaces/hyphens or a plural 's' are merged (most frequent spelling wins).
Step 2 (Claude): names sorted by head noun are sent in batches; the model returns groups that are the SAME concept
(synonyms, spellings, abbreviation expansions) - never broader/narrower pairs.
usage: python -I canonicalize.py [--model claude-haiku-5-5]
"""
import sys, os, json, glob, re, collections
from concurrent.futures import ThreadPoolExecutor
from dotenv import dotenv_values
import anthropic

KB = os.environ.get('SMF_KB', 'smf_kb')
PROJ = os.environ.get('SMF_PROJ', '.')
MODEL = sys.argv[sys.argv.index('--model') + 1] if '--model' in sys.argv else 'claude-haiku-5-5'
BATCH = 300


def norm(name):
    n = re.sub(r'[\s_\-]+', ' ', name.lower().strip()).strip(' .')
    return re.sub(r'^(the|a|an) ', '', n)


cnt, summ = collections.Counter(), {}
for f in glob.glob(os.path.join(KB, 'okf', 'pass1', 'R*.jsonl')):
    for line in open(f):
        for c in json.loads(line)['concepts']:
            n = norm(c['name'])
            cnt[n] += len(c['facts']) + 1
            summ.setdefault(n, c['summary'][:140])
print(len(cnt), 'distinct normalised names')

# step 1: rule merges
alias = {}
groups = collections.defaultdict(list)
for n in cnt:
    k = re.sub(r'[\s\-]', '', n)
    groups[re.sub(r's$', '', k)].append(n)
for g in groups.values():
    if len(g) > 1:
        top = max(g, key=lambda x: cnt[x])
        alias.update({x: top for x in g if x != top})
names = [n for n in cnt if n not in alias]
print(len(alias), 'rule merges;', len(names), 'names left')

# step 2: model merges
env = [v for v in dotenv_values(os.path.join(PROJ, 'pipeline', '.env')).values() if v]
api = [v for v in env if v.startswith('sk-ant-api')]
key = api[0] if api else next(v for v in env if v.startswith('sk-ant-'))
ws = None if api else next((v for v in env if v.startswith('wrkspc_')), None)
client = anthropic.Anthropic(api_key=key, max_retries=6, default_headers={'anthropic-workspace-id': ws} if ws else None)
SYSTEM = """You clean the concept list of a sheet metal forming knowledge base.
Find names in the list that denote exactly the SAME concept: synonyms, spelling variants, word-order variants,
abbreviation expansions (e.g. "lankford coefficient" = "plastic strain ratio" = "r value";
"binder force" = "blank holder force"). When unsure, keep names separate. Never merge a general concept with a more specific one (e.g. "springback" and
"springback in air bending" stay separate), and never merge different materials, processes or quantities.
For each group give the clearest standard name as canonical (it must be one of the group's names).
Return only real groups of 2 or more names; most names will be in no group."""
SCHEMA = {'type': 'object', 'additionalProperties': False, 'required': ['groups'],
          'properties': {'groups': {'type': 'array', 'items': {'type': 'object', 'additionalProperties': False,
                                    'required': ['canonical', 'members'],
                                    'properties': {'canonical': {'type': 'string'},
                                                   'members': {'type': 'array', 'items': {'type': 'string'}}}}}}}
names.sort(key=lambda n: (n.split()[-1], n))      # head noun first, so variants sit together


def run(batch):
    txt = '\n'.join(f'- {n} :: {summ[n]}' for n in batch)
    for attempt in range(4):
        try:
            r = client.messages.create(model=MODEL, max_tokens=16000, system=SYSTEM,
                                       output_config={'effort': 'low', 'format': {'type': 'json_schema', 'schema': SCHEMA}},
                                       messages=[{'role': 'user', 'content': txt}])
            return json.loads(next(b.text for b in r.content if b.type == 'text'))['groups'], r.usage
        except Exception as e:
            err = str(e)[:200]
    print('FAILED batch', err)
    return [], None


tin = tout = 0
batches = [names[i:i + BATCH] for i in range(0, len(names), BATCH)]
with ThreadPoolExecutor(8) as ex:
    for groups_, u in ex.map(run, batches):
        if u:
            tin += u.input_tokens; tout += u.output_tokens
        for g in groups_:
            mem = [m for m in g['members'] if m in cnt and m not in alias]
            if len(mem) < 2:
                continue
            top = g['canonical'] if g['canonical'] in mem else max(mem, key=lambda x: cnt[x])
            alias.update({m: top for m in mem if m != top})
# resolve chains a -> b -> c
for a in list(alias):
    seen = {a}
    while alias[a] in alias and alias[a] not in seen:
        seen.add(alias[a]); alias[a] = alias[alias[a]]
json.dump(alias, open(os.path.join(KB, 'okf', 'aliases.json'), 'w'), indent=0, ensure_ascii=False, sort_keys=True)
print(f'{len(alias)} aliases -> {len(cnt) - len(alias)} concepts; tokens in {tin:,} out {tout:,} '
      f'est. ${tin / 1e6 * 0.10 + tout / 1e6 * 0.50:.3f}')

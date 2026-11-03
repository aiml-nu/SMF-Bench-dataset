"""Pass 2 of the SMF-Bench OKF build: merge pass-1 concept notes into an OKF v0.2 bundle.

usage: python -I build_bundle.py <bundle_name> [--exclude-sources file.json] [--aliases aliases.json] [--model M] [--workers N]
  --exclude-sources: JSON list of source ids (e.g. the stamping test sources) whose facts are left out (KB-train variant).
  --aliases: {variant name: canonical name} map from the canonicalisation step.
Bundle layout: <category>/<slug>.md concept pages, references/R####.md source pages, index.md per directory, log.md.
Pages with many facts or several sources are consolidated by Claude; small ones are written directly from the notes.
Consolidated page text is cached in cache/pages/<hash>.json so rebuilding a variant only pays for changed pages.
"""
import sys, os, json, csv, re, glob, hashlib, datetime, threading, collections
from concurrent.futures import ThreadPoolExecutor
from dotenv import dotenv_values
import anthropic, yaml

KB = os.environ.get('SMF_KB', 'smf_kb')
PROJ = os.environ.get('SMF_PROJ', '.')
args = sys.argv[1:]
NAME = args[0]
MODEL = args[args.index('--model') + 1] if '--model' in args else 'claude-haiku-5-5'
WORKERS = int(args[args.index('--workers') + 1]) if '--workers' in args else 8
EXCLUDE = set(json.load(open(args[args.index('--exclude-sources') + 1]))) if '--exclude-sources' in args else set()
ALIASES = json.load(open(args[args.index('--aliases') + 1])) if '--aliases' in args else {}
OUT = os.path.join(KB, 'okf', 'bundles', NAME)
CACHE = os.path.join(KB, 'okf', 'cache', 'pages')
os.makedirs(CACHE, exist_ok=True)
NOW = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
ACTOR = f'smf-okf-builder/{MODEL}'
INV = {('R%04d' % int(r['id'])): r for r in csv.DictReader(open(os.path.join(PROJ, 'References_inventory.csv')))}
TYPE = {'process': 'Process', 'operation_or_technique': 'Operation', 'phenomenon': 'Phenomenon',
        'defect_or_failure': 'Defect', 'material': 'Material', 'property_or_parameter': 'Property',
        'model_or_theory': 'Model', 'equation_or_rule': 'Equation', 'test_method': 'Test Method',
        'tooling_or_equipment': 'Equipment', 'guideline_or_practice': 'Practice',
        'safety_hazard_or_control': 'Safety', 'economics_or_sustainability': 'Economics'}


def norm(name):
    n = re.sub(r'[\s_\-]+', ' ', name.lower().strip()).strip(' .')
    n = re.sub(r'^(the|a|an) ', '', n)
    return ALIASES.get(n, n)


def slug(n):
    return re.sub(r'[^a-z0-9]+', '-', n).strip('-')[:80]


# ---- gather notes -------------------------------------------------------------------------------------------
G = collections.defaultdict(lambda: {'facts': [], 'eqs': [], 'related': collections.Counter(), 'kind': collections.Counter(),
                                     'cat': collections.Counter(), 'summ': [], 'names': collections.Counter()})
for f in sorted(glob.glob(os.path.join(KB, 'okf', 'pass1', 'R*.jsonl'))):
    for line in open(f):
        r = json.loads(line)
        if r['rid'] in EXCLUDE:
            continue
        for c in r['concepts']:
            g = G[norm(c['name'])]
            g['names'][c['name']] += 1
            g['kind'][c['kind']] += 1
            g['cat'][c['category']] += 1
            g['summ'].append(c['summary'])
            g['facts'] += [(r['rid'], x['pages'], x['statement']) for x in c['facts']]
            g['eqs'] += [(r['rid'], e['pages'], e['latex'], e['meaning']) for e in c['equations']]
            g['related'].update(norm(x) for x in c['related'])
G = {k: v for k, v in G.items() if v['facts'] or v['eqs']}
path = {k: f"/{v['cat'].most_common(1)[0][0]}/{slug(k)}.md" for k, v in G.items()}
print(len(G), 'concepts', sum(len(v['facts']) for v in G.values()), 'facts', 'excluded sources:', len(EXCLUDE))

# ---- consolidation by Claude ---------------------------------------------------------------------------------
env = [v for v in dotenv_values(os.path.join(PROJ, 'pipeline', '.env')).values() if v]
api = [v for v in env if v.startswith('sk-ant-api')]
key = api[0] if api else next(v for v in env if v.startswith('sk-ant-'))
ws = None if api else next((v for v in env if v.startswith('wrkspc_')), None)
client = anthropic.Anthropic(api_key=key, max_retries=6, default_headers={'anthropic-workspace-id': ws} if ws else None)

SYSTEM = """You write one concept page of a sheet metal forming knowledge base from extracted notes.
Use ONLY the notes given; add no outside facts. Merge duplicate or overlapping notes into one statement, keep every
distinct number, condition, material and cause. If notes disagree, keep both and say they disagree.
Cite every statement with footnote markers of its source ids exactly as given, e.g. "...[^R0381]" or "...[^R0381][^R0012]".
Write markdown with these sections (omit a section that would be empty):
# Definition   (2-4 sentences)
# Key facts    (bullets, grouped with ### sub-headings when there are many)
# Equations    (LaTeX in $...$ with symbol meanings)
# Practical guidance   (only if the notes contain recommendations)
Do not write footnote definitions, a related-concepts section or a title heading; they are added automatically.
Also give a one-sentence description and up to 6 short lower-case tags."""
PSCHEMA = {'type': 'object', 'additionalProperties': False, 'required': ['description', 'tags', 'body'],
           'properties': {'description': {'type': 'string'}, 'tags': {'type': 'array', 'items': {'type': 'string'}},
                          'body': {'type': 'string'}}}
MAX_FACTS = 400   # per page input cap (largest concepts); deterministic order, most-cited sources first


def notes_text(k, g):
    by_src = collections.Counter(r for r, _, _ in g['facts'])
    facts = sorted(g['facts'], key=lambda x: (-by_src[x[0]], x[0]))[:MAX_FACTS]
    lines = [f'Concept: {k}', 'Summaries: ' + ' | '.join(dict.fromkeys(g['summ']))[:3000], '', 'Facts:']
    lines += [f'- [{r} p{",".join(map(str, p))}] {s}' for r, p, s in facts]
    if g['eqs']:
        lines += ['', 'Equations:'] + [f'- [{r} p{",".join(map(str, p))}] {l} -- {m}' for r, p, l, m in g['eqs'][:60]]
    return '\n'.join(lines)


def consolidate(k):
    g = G[k]
    txt = notes_text(k, g)
    h = hashlib.sha256((MODEL + SYSTEM + txt).encode()).hexdigest()[:20]
    cp = os.path.join(CACHE, h + '.json')
    if os.path.exists(cp):
        return k, json.load(open(cp)), None
    for attempt in range(4):
        try:
            r = client.messages.create(model=MODEL, max_tokens=16000, system=SYSTEM,
                                       output_config={'effort': 'low', 'format': {'type': 'json_schema', 'schema': PSCHEMA}},
                                       messages=[{'role': 'user', 'content': txt}])
            d = json.loads(next(b.text for b in r.content if b.type == 'text'))
            json.dump(d, open(cp, 'w'))
            return k, d, (r.usage.input_tokens, r.usage.output_tokens)
        except Exception as e:
            err = str(e)[:200]
    print('FAILED page', k, err, flush=True)
    return k, None, None


def direct(k):
    g = G[k]
    body = ['# Definition', '', g['summ'][0], '', '# Key facts', '']
    body += [f'- {s}[^{r}]' for r, _, s in g['facts']]
    if g['eqs']:
        body += ['', '# Equations', ''] + [f'- ${l}$ — {m}[^{r}]' for r, _, l, m in g['eqs']]
    return {'description': g['summ'][0], 'tags': [], 'body': '\n'.join(body)}


big = [k for k, g in G.items() if len(g['facts']) > 4 or len({r for r, _, _ in g['facts']}) > 1]
pages, tin, tout = {}, 0, 0
with ThreadPoolExecutor(WORKERS) as ex:
    for n, (k, d, u) in enumerate(ex.map(consolidate, big), 1):
        pages[k] = d
        if u:
            tin += u[0]; tout += u[1]
        if n % 100 == 0:
            print(n, '/', len(big), 'pages', flush=True)
for k in G:
    if not pages.get(k):
        pages[k] = direct(k)

# ---- write bundle ---------------------------------------------------------------------------------------------
if os.path.exists(OUT):   # keep old builds reversible
    os.rename(OUT, OUT + '_old_' + NOW.replace(':', ''))
os.makedirs(OUT)
used_by = collections.defaultdict(set)
for k, g in G.items():
    d, srcs = pages[k], sorted({r for r, _, _ in g['facts']} | {r for r, *_ in g['eqs']})
    for r in srcs:
        used_by[r].add(k)
    pg = collections.defaultdict(set)
    for r, p, *_ in g['facts'] + g['eqs']:
        pg[r].update(p)
    fm = {'type': TYPE[g['kind'].most_common(1)[0][0]], 'title': g['names'].most_common(1)[0][0],
          'description': d['description'], 'tags': d['tags'],
          'aliases': sorted(set(g['names']) - {g['names'].most_common(1)[0][0]}),
          'sources': [{'id': r, 'resource': f'/references/{r}.md', 'title': INV[r]['title']} for r in srcs],
          'generated': {'by': ACTOR, 'at': NOW}, 'status': 'draft'}
    if not fm['aliases']:
        del fm['aliases']
    rel = [x for x, _ in g['related'].most_common() if x in path and x != k][:12]
    body = re.sub(r'\[\^(R\d{4})[^\]]*\]', r'[^\1]', d['body'].strip())   # '[^R0151 p65]' -> '[^R0151]' (pages are in the footnote)
    cited = set(re.findall(r'\[\^(R\d{4})\]', body))
    body = re.sub(r'\[\^(R\d{4})\]', lambda m: m.group(0) if m.group(1) in srcs else '', body)   # drop invented ids
    if rel:
        body += '\n\n# Related concepts\n\n' + '\n'.join(f'- [{G[x]["names"].most_common(1)[0][0]}]({path[x]})' for x in rel)
    foot = [f'[^{r}]: {INV[r]["title"]} ({INV[r]["year"]}), p. {", ".join(map(str, sorted(pg[r])))}' for r in srcs if r in cited]
    text = '---\n' + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=1000) + '---\n\n' + body + '\n\n' + '\n'.join(foot) + '\n'
    fp = OUT + path[k]
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(text)

os.makedirs(os.path.join(OUT, 'references'))
for r, ks in used_by.items():
    x = INV[r]
    fm = {'type': 'Reference', 'title': x['title'], 'description': f"{x['type'].replace('_', ' ')}, {x['venue']}, {x['year']}",
          'tags': [t.strip() for t in x['processes'].split(';') if t.strip()],
          'resource': f'local:References/{x["file_path"]}', 'generated': {'by': ACTOR, 'at': NOW}}
    body = '# Concepts drawn from this reference\n\n' + '\n'.join(
        f'- [{G[k]["names"].most_common(1)[0][0]}]({path[k]})' for k in sorted(ks))
    open(os.path.join(OUT, 'references', r + '.md'), 'w', encoding='utf-8').write(
        '---\n' + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=1000) + '---\n\n' + body + '\n')

# index.md per directory (no frontmatter, except okf_version at the root) and log.md
for d in sorted({os.path.dirname(p) for p in path.values()} | {'/references'}):
    items = []
    for f in sorted(glob.glob(OUT + d + '/*.md')):
        if os.path.basename(f) in ('index.md', 'log.md'):
            continue
        fm = yaml.safe_load(open(f).read().split('---\n')[1])
        items.append(f"* [{fm['title']}]({os.path.basename(f)}) - {fm.get('description', '')}")
    open(OUT + d + '/index.md', 'w').write(f'# {d.strip("/").replace("_", " ").capitalize()}\n\n' + '\n'.join(items) + '\n')
dirs = sorted({os.path.dirname(p) for p in path.values()})
root = ['---', 'okf_version: "0.2"', '---', '', f'# SMF knowledge base ({NAME})', '',
        f'Sheet metal forming knowledge extracted from {len(used_by)} references; {len(G)} concepts.', '', '# Categories', '']
root += [f'* [{d.strip("/").replace("_", " ")}]({d.strip("/")}/) - {len(glob.glob(OUT + d + "/*.md")) - 1} concepts' for d in dirs]
root += ['* [references](references/) - source documents (metadata only)']
open(os.path.join(OUT, 'index.md'), 'w').write('\n'.join(root) + '\n')
open(os.path.join(OUT, 'log.md'), 'w').write(
    f'# Directory Update Log\n\n## {NOW[:10]}\n* **Creation**: Built by {ACTOR} from pass-1 notes of {len(used_by)} references'
    + (f' (excluding {len(EXCLUDE)} sources)' if EXCLUDE else '') + '.\n')
print(f'wrote {OUT}: {len(G)} concept pages ({len(big)} consolidated), {len(used_by)} reference pages')
print(f'new tokens in {tin:,} out {tout:,}  est. cost ${tin / 1e6 * 0.10 + tout / 1e6 * 0.50:.3f}')

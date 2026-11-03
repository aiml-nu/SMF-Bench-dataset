"""Retrieve context for every SMF-Bench question (all splits + L1_open) from one knowledge base.

usage: ~/vllmenv/bin/python -I retrieve.py rag|okf [--bundle smf_full] [--exclude-sources f.json] [--words 2000]
                                            [--items f.jsonl --name out] [--per-page 350]
  rag: hybrid search (Qwen3-Embedding dense + BM25, reciprocal-rank fusion) over rag/chunks.jsonl, best chunks first.
  okf: the same hybrid search over the bundle's concept pages, then 1-hop linked pages; pages cut to fit the budget.
  --per-page N (okf only): from each page keep only its best-matching sections (BM25 vs the question), at most N words,
  so more pages (incl. linked ones) fit in the budget. Default off (benchmark contexts were built without it).
Both fill the same word budget (default 2000 words) so the two knowledge bases get equal context.
Writes <kb>/retrieval/<name>.jsonl: {id, context, units:[chunk ids or page paths], rids:[source ids]}.
Retrieval is done once, offline, so every model sees exactly the same context.
"""
import sys, os, json, re, math, glob, collections
import numpy as np, torch
sys.path.insert(0, os.path.join(os.environ.get('SMF_PROJ', '.'), 'evaluation', 'common'))
import bench
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import embed

KB = os.environ.get('SMF_KB', 'smf_kb')
a = sys.argv
MODE = a[1]
BUNDLE = a[a.index('--bundle') + 1] if '--bundle' in a else 'smf_full'
WORDS = int(a[a.index('--words') + 1]) if '--words' in a else 2000
ITEMS = a[a.index('--items') + 1] if '--items' in a else None
PER_PAGE = int(a[a.index('--per-page') + 1]) if '--per-page' in a else 0
EXCLUDE = set(json.load(open(a[a.index('--exclude-sources') + 1]))) if '--exclude-sources' in a else set()
TASK = 'Instruct: Given an exam question on sheet metal forming, retrieve passages that help answer it\nQuery:'
torch.set_num_threads(48)   # shares the CPU with embed.py
TOK = re.compile(r'[a-z0-9]+(?:[.\-][a-z0-9]+)*')


def bm25_scores(docs_tok, k1=1.5, b=0.75):
    df = collections.Counter(t for d in docs_tok for t in set(d))
    N, avg = len(docs_tok), sum(map(len, docs_tok)) / len(docs_tok)
    idf = {t: math.log(1 + (N - n + .5) / (n + .5)) for t, n in df.items()}
    post = collections.defaultdict(list)
    for j, d in enumerate(docs_tok):
        for t, f in collections.Counter(d).items():
            post[t].append((j, f * (k1 + 1) / (f + k1 * (1 - b + b * len(d) / avg))))

    def score(q):
        s = np.zeros(N, dtype=np.float32)
        for t in set(TOK.findall(q.lower())):
            for j, w in post.get(t, ()):
                s[j] += idf[t] * w
        return s
    return score


def query_text(i):
    q = i['stem']
    if i.get('options'):
        q += '\n' + '\n'.join(f'{k}) {v}' for k, v in i['options'].items())
    return q


# ---- knowledge units -------------------------------------------------------------------------------------------
if MODE == 'rag':
    units = [json.loads(l) for l in open(os.path.join(KB, 'rag', 'chunks.jsonl'))]
    emb = np.load(os.path.join(KB, 'rag', 'emb_chunks.npy')).astype(np.float32)
    keep = [j for j, u in enumerate(units) if u['rid'] not in EXCLUDE]
    units, emb = [units[j] for j in keep], emb[keep]
    for u in units:
        u['key'], u['rids'], u['body'], u['links'] = u['cid'], [u['rid']], u['text'], []
else:
    import yaml
    root = os.path.join(KB, 'okf', 'bundles', BUNDLE)
    units = []
    for f in sorted(glob.glob(root + '/**/*.md', recursive=True)):
        rel = f[len(root):]
        if rel.startswith('/references/') or os.path.basename(f) in ('index.md', 'log.md'):
            continue
        txt = open(f, encoding='utf-8').read()
        fm = yaml.safe_load(txt.split('---\n')[1])
        body = txt.split('---\n', 2)[2]
        body = re.sub(r'\n\[\^R\d{4}\]:.*', '', body)                 # footnote definitions
        rel_links = re.findall(r'\]\((/[^)]+\.md)\)', body.split('# Related concepts')[-1]) if '# Related concepts' in body else []
        body = re.sub(r'\[\^R\d{4}\]', '', body.split('# Related concepts')[0]).strip()
        units.append({'key': rel, 'rids': [s['id'] for s in fm.get('sources', [])], 'links': rel_links,
                      'body': f"## {fm['title']}\n{body}", 'title': fm['title']})
    emb_path = os.path.join(KB, 'okf', 'bundles', BUNDLE + '_emb.npy')
    if os.path.exists(emb_path) and len(np.load(emb_path)) == len(units):
        emb = np.load(emb_path).astype(np.float32)
    else:
        tok, mod = embed.load_model()
        emb = embed.encode([u['body'][:2500] for u in units], tok, mod)   # title + definition + first facts
        np.save(emb_path, emb); emb = emb.astype(np.float32)
    if EXCLUDE:                                               # drop every page that cites an excluded source
        keep = [j for j, u in enumerate(units) if not set(u['rids']) & EXCLUDE]
        units, emb = [units[j] for j in keep], emb[keep]
by_key = {u['key']: j for j, u in enumerate(units)}
bm25 = bm25_scores([TOK.findall(u['body'].lower()) for u in units])
print(MODE, len(units), 'units', flush=True)

def best_sections(body, q, k1=1.5, b=0.75):
    """Title line + the page sections that best match the question (BM25), up to PER_PAGE words, in page order."""
    title, rest = body.split('\n', 1) if '\n' in body else (body, '')
    secs = [x for x in re.split(r'\n(?=#{1,3} )', rest) if x.strip()]
    qt = set(TOK.findall(q.lower()))
    def sc(x):
        tf = collections.Counter(TOK.findall(x.lower())); L = sum(tf.values()) or 1
        return sum(IDF.get(t, 0) * tf[t] * (k1 + 1) / (tf[t] + k1 * (1 - b + b * L / 150)) for t in qt if t in tf)
    keep, n = set(), len(title.split())
    for k in sorted(range(len(secs)), key=lambda k: -sc(secs[k])):
        w = len(secs[k].split())
        if n + w <= PER_PAGE or not keep:
            keep.add(k); n += w
    return '\n'.join([title] + [secs[k] for k in sorted(keep)])


_df = collections.Counter(t for u in units for t in set(TOK.findall(u['body'].lower())))
IDF = {t: math.log(1 + (len(units) - c + .5) / (c + .5)) for t, c in _df.items()}

# ---- questions ---------------------------------------------------------------------------------------------------
items = ([json.loads(l) for l in open(ITEMS)] if ITEMS                   # e.g. fine-tuning items
         else bench.load_items() + bench.load_variant('L1_open'))
tok, mod = embed.load_model()
qemb = embed.encode([TASK + query_text(i) for i in items], tok, mod).astype(np.float32)

name = MODE if MODE == 'rag' else BUNDLE
name += '_excl%d' % len(EXCLUDE) if EXCLUDE else ''
name = a[a.index('--name') + 1] if '--name' in a else name
os.makedirs(os.path.join(KB, MODE, 'retrieval'), exist_ok=True)
out = open(os.path.join(KB, MODE, 'retrieval', name + '.jsonl'), 'w', encoding='utf-8')
for n, i in enumerate(items):
    dense = emb @ qemb[n]
    lex = bm25(query_text(i))
    rank = np.zeros(len(units))
    for s in (dense, lex):                                     # reciprocal-rank fusion, k = 60
        top = np.argsort(-s)[:100]
        rank[top] += 1 / (60 + np.arange(1, len(top) + 1))
    order = [j for j in np.argsort(-rank) if rank[j] > 0]
    picked, words = [], 0
    if MODE == 'okf':                                          # best pages, then their linked pages
        seeds = order[:3]
        cand = seeds + [by_key[l] for s in seeds for l in units[s]['links'] if l in by_key] + order[3:]
    else:
        cand = order
    for j in dict.fromkeys(cand):
        w = (best_sections(units[j]['body'], query_text(i)) if PER_PAGE else units[j]['body']).split()
        if words >= WORDS:
            break
        take = w[:WORDS - words] if MODE == 'okf' else (w if words + len(w) <= WORDS + 100 else [])
        if take:
            picked.append((j, ' '.join(take))); words += len(take)
    ctx = '\n\n'.join(f'[{k + 1}] ' + t for k, (_, t) in enumerate(picked))
    out.write(json.dumps({'id': i['id'], 'context': ctx, 'units': [units[j]['key'] for j, _ in picked],
                          'rids': sorted({r for j, _ in picked for r in units[j]['rids']})}, ensure_ascii=False) + '\n')
print('wrote', len(items), 'contexts ->', out.name)

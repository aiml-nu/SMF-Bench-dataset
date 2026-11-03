"""Check an OKF v0.2 bundle against SPEC.md §11 (+ link check). usage: python -I validate_okf.py <bundle_dir>"""
import sys, os, re, glob, yaml
B = sys.argv[1].rstrip('/')
bad, n, links, broken = [], 0, 0, 0
for f in glob.glob(B + '/**/*.md', recursive=True):
    base, txt = os.path.basename(f), open(f, encoding='utf-8').read()
    if base in ('index.md', 'log.md'):
        if txt.startswith('---') and f != B + '/index.md':
            bad.append((f, 'frontmatter in index/log'))
        continue
    n += 1
    m = re.match(r'---\n(.*?)\n---\n', txt, re.S)
    try:
        fm = yaml.safe_load(m.group(1)) if m else None
    except yaml.YAMLError as e:
        fm = None
    if not isinstance(fm, dict) or not fm.get('type'):
        bad.append((f, 'no parseable frontmatter with type')); continue
    for t in re.findall(r'\]\((/[^)]+\.md)\)', txt):
        links += 1; broken += not os.path.exists(B + t)
print(f'{n} concepts, {len(bad)} non-conformant, {links} internal links, {broken} broken')
for b in bad[:20]: print(' ', b)

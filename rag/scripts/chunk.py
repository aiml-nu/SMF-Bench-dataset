"""Split the extracted reference text into overlapping chunks for vector/BM25 retrieval.
text/R####.jsonl -> rag/chunks.jsonl {cid, rid, pages, text}. ~400 words per chunk, 60-word overlap, page numbers kept."""
import json, glob, os, re
KB = os.environ.get('SMF_KB', 'smf_kb')
SIZE, OVER = 400, 60
out = open(os.path.join(KB, 'rag', 'chunks.jsonl'), 'w', encoding='utf-8')
n = skipped = 0
for f in sorted(glob.glob(os.path.join(KB, 'text', 'R*.jsonl'))):
    rid = os.path.basename(f)[:-6]
    words = []                      # (word, page)
    for line in open(f):
        p = json.loads(line)
        words += [(w, p['page']) for w in re.sub(r'-\n(\w)', r'\1', p['text']).split()]
    if len(words) < 50:
        skipped += 1; continue
    for i in range(0, max(1, len(words) - OVER), SIZE - OVER):
        part = words[i:i + SIZE]
        if len(part) < 40 and i:
            break
        out.write(json.dumps({'cid': f'{rid}-c{n:05d}', 'rid': rid, 'pages': sorted({p for _, p in part}),
                              'text': ' '.join(w for w, _ in part)}, ensure_ascii=False) + '\n')
        n += 1
print(n, 'chunks;', skipped, 'refs without usable text')

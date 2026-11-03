# RAG recipe

The RAG passage index is **not** distributed, because its passages are verbatim text of the (copyrighted) sources.
This folder lets anyone who has the sources rebuild the exact same index.

- `chunks_manifest.jsonl`: the 18,815 passages used in the paper: passage id (`cid`), source id (`rid`, see
  `data/sources.csv`), page numbers and word count (no text).
- `scripts/chunk.py`: per-page source text → passages of ~400 words with a 60-word overlap, page numbers kept.
- `scripts/embed.py`: embeds the passages with Qwen3-Embedding-0.6B (last-token pooling, L2-normalised).
- `scripts/retrieve.py`: hybrid search (dense embeddings + BM25, reciprocal-rank fusion) for each question; fills a
  2,000-word context budget. The same script builds the OKF contexts (`okf` mode: concept pages + 1-hop linked pages),
  so both knowledge bases get the same budget. The hybrid condition uses 700 words of OKF (`--per-page 350`) and
  1,300 words of RAG.

Paths are set with environment variables: `SMF_KB` (knowledge-base folder), `SMF_PROJ` (folder with
`evaluation/common/bench.py`), `SMF_EMB_MODEL` (embedding model; default `Qwen/Qwen3-Embedding-0.6B`).

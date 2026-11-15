# SMF-Bench

**A source-grounded benchmark of large language model knowledge in sheet metal forming.**

SMF-Bench v1.0 contains **2,839 questions** on sheet metal forming, written from **546 technical sources** (journal and
conference papers, books, theses, technical reports, lecture notes, manuals). Every question carries a page-cited
evidence quote from its source.

The paper's corpus has 582 documents; 546 of them yielded questions and are listed in `data/sources.csv`. The other
36 (front matter, product pages and very short files) are part of the knowledge base used for RAG and OKF only.

Paper: *SMF-Bench: Shaping General Foundation Models into Sheet Metal Forming Experts*,
Zahra Sadeghi, Naichen Shi and Ping Guo, Northwestern University (under review).

## Levels

| Level | Type | Items | Scoring |
|---|---|---|---|
| L1 | multiple choice, 4 options, one correct | 595 | exact match |
| L2 | multi-select, 5 options, 1–5 correct | 605 | exact set |
| L3a | numerical (single calculation or recalled value) | 344 | within `tolerance` |
| L3b | multi-step numerical (2–4 steps, all inputs in the stem) | 139 | within `tolerance` (±1 %) |
| L4 | open-ended: explain a mechanism (583) or evaluate a process choice (573) | 1,156 | coverage of 4 `key_points` |
| L1o | open variant of L1 (stem without options) | 592 | judged against `reference_answer` |

Topic categories (all 2,839 items, one per item): process design & simulation 549, plasticity 345, formability &
failure 324, hardening & microstructure 279, testing & characterisation 257, tribology 204, springback & residual
stress 203, tooling & equipment 190, rate & temperature effects 144, quality & defects 126, economics &
sustainability 119, safety 99.

Processes (all 2,839 items; an item can name more than one): deep drawing & stamping 817, bending 352, cutting 210,
hot & warm forming 181, hand & craft forming 175, stretch forming 136, incremental forming 102, high-velocity forming 64,
hydroforming & rubber-pad forming 63, roll forming 45, spinning & flow forming 37; 1,026 items are general (not tied to
one process). The values are in the `process` field.

## Files

| File | Content |
|---|---|
| `data/smf_bench_v1.0.jsonl` | all 2,839 items (one JSON object per line) |
| `data/L1.jsonl`, `L2.jsonl`, `L3a.jsonl`, `L3b.jsonl`, `L4.jsonl` | the same items split by level |
| `data/L1_open.jsonl` | open (no-options) variant of L1 |
| `data/sources.csv` | the 546 sources: `source_id`, type, title, venue, year |
| `data/ERRATA_v1.0.json` | known issues found after the freeze (to be fixed in v1.1) |
| `writing_spec/PROMPT_v3.md` | the full writing specification given to the item-writing agents |
| `okf/` | the knowledge base in Open Knowledge Format (OKF): linked concept pages (see `okf/README.md`) |
| `okf_build/` | scripts that built the OKF pages |
| `rag/` | RAG recipe: passage list (no text) and scripts to rebuild the index (see `rag/README.md`) |
| `SHA256SUMS` | checksums of the data files |

## Item format

Common fields: `id` (`R####-Q#`; `R####` = `source_id`), `source_id`, `level`, `type`, `stem`, `category`,
`subtopic`, `process` (list), `material` (list), `difficulty`, `evidence` (quotes with page numbers).

- **L1** (`mcq`): `options` A–D, `answer` (letter).
- **L2** (`multi_select`): `options` A–E, `answer` (list of letters).
- **L3a / L3b** (`numeric`): `answer`, `unit`, `tolerance` (absolute), `item_kind`; L3b also has `sublevel` = `"L3b"`,
  `steps`, `unit_conversion` and a worked `solution`. Some L3b fields are stored as strings; cast before use.
- **L4** (`open_mechanism`, `open_evaluation`): `reference_answer` and four `key_points`.
- **L1o**: `base_id` (the L1 item), `reference_answer`, `wrong_answers`, `grading_note`.

## How the benchmark was built

Items were written and checked by AI agents (Claude Opus 5.5) under a fixed protocol: one block of items per source,
each answer derivable from the source, each item supported by a verbatim, page-cited quote. A separate agent checked
every item against its source; scripts checked format and that every quote appears in the source text. Further
quality control: deduplication (174 items removed), three rounds of L2 ambiguity review, tightened L3a tolerances with
blind recomputation, and an independent recomputation of all L3b keys. The first author checked a sample of 400 items
against their sources. Details are in the paper.

## Copyright

The source documents are **not** distributed. Each item cites its source (`data/sources.csv`) and page, and contains
only short quotations for verification.

## License

MIT License, see [LICENSE](LICENSE).

## Citation

```bibtex
@article{sadeghi2026smfbench,
  title  = {{SMF-Bench}: Shaping General Foundation Models into Sheet Metal Forming Experts},
  author = {Sadeghi, Zahra and Guo, Ping},
  year   = {2026},
  note   = {Under review}
}
```

Contact: Ping Guo (ping.guo@northwestern.edu), Zahra Sadeghi (ZahraSadeghi2028@u.northwestern.edu).

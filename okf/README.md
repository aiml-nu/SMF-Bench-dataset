# OKF knowledge base

`bundle/` is the sheet-metal-forming knowledge base in Google's
[Open Knowledge Format](https://github.com/GoogleCloudPlatform/open-knowledge-format) (OKF v0.2), used as the "OKF"
condition in the paper.

- **5,985 concept pages** (plus 576 reference pages and index pages), **30,182 links**, 0 format errors.
- Pages are grouped by the 12 benchmark categories (`plasticity/`, `formability_failure/`, ...).
- Each page is an AI-written summary (Claude Haiku 5.5) of what the sources say about one concept. Every statement
  cites its source and page numbers (footnotes `[^R####]`); `references/` lists the sources.
- Faithfulness check: 400 random statements were checked against the cited source pages by an LLM judge; 95.0 %
  were supported (95 % CI 92.9–97.1), 3.8 % partly supported, 1.2 % not supported.
- The pages are summaries, not copies of the sources; the source documents themselves are not included.

Being plain Markdown with YAML front matter, the bundle can be read in any editor, kept in git and loaded by any model
or agent. Validate with `python okf_build/scripts/validate_okf.py okf/bundle`.

How it was built: `okf_build/scripts/` (needs the source PDFs as per-page text and an Anthropic API key):
`extract_concepts.py` (concept notes with page-cited facts per source) → `canonicalize.py` + `verify_aliases.py`
(merge duplicate concept names) → `build_bundle.py` (write the pages) → `validate_okf.py`.

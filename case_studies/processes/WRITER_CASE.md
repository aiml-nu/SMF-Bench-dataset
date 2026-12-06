# Writing one process-planning case study (SMF-Bench, Dec 2026)

You write ONE realistic process-planning task for a sheet metal forming (SMF) process, plus a FROZEN answer key that
will be used to score ten LLMs automatically. Quality and correctness of the key matter more than anything else:
an earlier case study was criticised because the key was changed after scoring and some accepted ranges were
inconsistent. Your key must be right the first time, fully sourced, and internally consistent.

## Output
Write exactly one file: `/home/zahra/NAMRC 2027/evaluation/case_study/processes/cases/<CASE_ID>.json` (UTF-8, valid JSON),
with these fields:

```json
{
 "id": "<CASE_ID>",
 "process": "<process name>",
 "title": "<short part title>",
 "prompt": "<the full task text given to the model, see rules below>",
 "json_fields": ["field_a", "field_b", "..."],
 "checks": [
   {"name": "short_name", "field": "field_a", "kind": "range", "lo": 0.0, "hi": 0.0, "unit": "mm",
    "basis": "how the key value is computed from the prompt data (formula with numbers)",
    "key_value": 0.0,
    "why_this_range": "why lo/hi accept every legitimate textbook method and reject wrong ones",
    "sources": [{"ref": "R0123 or new-ref id", "page": 12, "quote": "short verbatim quote that supports the rule/value"}]},
   {"name": "...", "field": "field_b", "kind": "int_in", "values": [3, 4], "...": "..."},
   {"name": "...", "field": "field_c", "kind": "ge_field", "other": "field_d", "factor": 1.0, "...": "..."}
 ],
 "critical": [{"check": "short_name", "why": "this failure would scrap parts / break tools / fail the tryout"}],
 "key_points": ["4 short statements an expert answer must contain (mechanisms, defect risks and remedies, judgement)"],
 "accepted_methods": "text for the judge: alternative methods/formulas that are acceptable even if they give different values",
 "worked_solution": "a complete expert solution, step by step, with all numbers"
}
```

Check kinds: `range` (number within [lo, hi]), `int_in` (integer in the list), `ge_field` (field >= factor x other field;
use for 'press capacity >= the model's own force'). Use 6-9 checks. Every check must be decidable from the JSON block alone.
`critical`: 1-2 checks whose failure would be a real engineering failure (e.g. too few passes -> cracking; force
underestimated -> press overload).

## Rules for the prompt
- Same style as the existing deep-drawing case (see `/home/zahra/NAMRC 2027/evaluation/case_study/deep_drawing/key.py`,
  variable PROMPT): "You are the process planner for a ... job. Plan the production of the following part." Then the part,
  material (with yield strength, tensile strength and the properties needed), dimensions, equipment; then numbered tasks;
  then "Explain your reasoning and calculations. End your answer with a JSON block in exactly this form (numbers only):"
  and a ```json block listing every field in `json_fields` with 0 placeholders. Units in field names (e.g. `_mm`, `_kN`, `_MPa`, `_pct`).
- Give all data needed; do not hint at the answer; the part must be realistic for industry.
- Include one task on the main defect risks and how to prevent them (scored by key points, not by checks).

## Rules for the key
- Every number and rule must come from our source library with page-cited quotes. Search the text with grep:
  old corpus `/home/zahra/smf_kb/text/R*.jsonl` (one JSON line per page: {"page", "text"}; titles in
  `/home/zahra/NAMRC 2027/References_inventory.csv`), new references `/home/zahra/smf_kb/new_refs/kb/chunks.jsonl` and
  `chunks2.jsonl` ({"cid", "rid", "text"}; titles in `/home/zahra/smf_kb/new_refs/<area>/refs.csv`, column ref_id).
  Prefer textbooks and handbooks. Quote exactly (short).
- Ranges must accept every common textbook method (different handbooks use different constants) and reject clearly
  wrong answers. Where handbooks disagree, the range spans them and `why_this_range` says so. Avoid checks that only an
  unusual method passes. Do not use checks for quantities with no accepted textbook method.
- Compute the key values yourself and show the arithmetic in `basis` and `worked_solution`. Double-check units.
- The key is frozen after an independent check; it must not depend on seeing any model answer.
- Do not run any LLM API or model; do not modify any other file; do not delete anything.

At the end, report: the file path, the checks with key value and range, and any point where you were unsure.

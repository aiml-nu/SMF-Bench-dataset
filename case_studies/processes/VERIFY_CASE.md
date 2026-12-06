# Blind check of one process-planning case key (SMF-Bench, Dec 2026)

Another agent wrote a process-planning task and an answer key. You check the key WITHOUT seeing its values.
Input: `/home/zahra/NAMRC 2027/evaluation/case_study/processes/blind/<CASE_ID>.json`. It holds the task (`prompt`), the
JSON fields and, for each check, its name, field, kind and `basis_hint` (what is checked, no numbers). Key values,
ranges, sources and the worked solution are hidden on purpose. Do not open `cases/` or any other file of this folder.

Do this:
1. Solve the task yourself as an expert forming engineer, using our source library (grep):
   old corpus `/home/zahra/smf_kb/text/R*.jsonl` (one JSON line per page {"page","text"}; titles in
   `/home/zahra/NAMRC 2027/References_inventory.csv`), new references `/home/zahra/smf_kb/new_refs/kb/chunks.jsonl`,
   `chunks2.jsonl` ({"cid","rid","text"}). Cite page/chunk and a short exact quote for each rule or constant.
2. For every check, give your own key value and the range of values that a competent engineer using any common textbook
   method would obtain (lo, hi), or the accepted integer set. Say which methods/constants define the range.
3. Note anything in the task text that is ambiguous, missing or unrealistic.

Write `/home/zahra/NAMRC 2027/evaluation/case_study/processes/verify/<CASE_ID>.json`:
{"id": "...", "checks": [{"name": "...", "key_value": 0, "lo": 0, "hi": 0, "values": [], "method": "...",
  "sources": [{"ref": "...", "page": 0, "quote": "..."}]}], "task_issues": ["..."], "worked_solution": "..."}
Do not run any LLM API or model, do not modify or delete other files. Report a short summary at the end.

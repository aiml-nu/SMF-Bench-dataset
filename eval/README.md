# Evaluation code

The exact prompts, answer parsing, scoring and LLM-judge instructions used in the paper.

- `bench.py`: system prompts, question prompts for every level, the prompt for the knowledge conditions
  (retrieved context placed before the unchanged question), answer parsing and scoring of L1, L2 and L3.
- `score_run.py`: level scores of a run.
- `judge_open.py`: judge instructions for the open variant of L1 (L1o).
- `judge_l4.py`: judge instructions for L4 (key-point coverage and major errors).

Judge: `gemini-4-argon`, API default settings, JSON output. API keys are read from a local `.env` file,
which is not part of this repository. Paths in the scripts follow the authors' directory layout and may need adjusting.

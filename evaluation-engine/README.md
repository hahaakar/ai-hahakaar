# HAHAAKAR Evaluation Engine

Python 3.10+, standard-library runtime; pytest is used for tests.

```bash
cd evaluation-engine
python -m pip install -e .
python -m pip install pytest
pytest
```

Set the relevant key in your shell (never commit keys):
- OpenAI: `OPENAI_API_KEY`
- Gemini: `GEMINI_API_KEY`
- Anthropic: `ANTHROPIC_API_KEY`

Optional model overrides: `OPENAI_MODEL`, `GEMINI_MODEL`, `ANTHROPIC_MODEL`.

Run a small paid API experiment only after checking the provider's current pricing and confirming:
```bash
hahakaar run --provider openai --category logic_trap --limit 2 --confirm-billing
hahakaar run --provider gemini --category logic_trap --limit 2 --confirm-billing
hahakaar run --provider claude --category logic_trap --limit 2 --confirm-billing
hahakaar leaderboard
```

Results are appended to a local JSONL file. They remain unreviewed by default. The leaderboard includes only records explicitly marked approved with a human overall score from 0 to 4. This release intentionally does not claim automated correctness.

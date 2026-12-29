# HAHAAKAR Evaluation Engine

Python 3.10+, standard-library runtime; pytest is used for tests.

    cd evaluation-engine
    python -m pip install -e .
    python -m pip install pytest
    python -m pytest -v

## Safe local pipeline test (no API key, no network, no billing)

Run one synthetic case through the CLI:

    hahakaar run --provider mock --category logic_trap --limit 1 --dataset-version local-smoke-v1 --output results/mock-results.jsonl

Mock mode is deterministic and explicitly labelled synthetic. It verifies dataset loading, record creation, triage, and output writing only. It does not generate an AI answer, measure model behaviour, or produce benchmark evidence. Mock records are excluded from leaderboard aggregation, even if a record is manually marked approved.

Generate a blank, dimension-based human review form:

    hahakaar review-template --case-id LOGIC-001 --reviewer-id reviewer-1 --output results/reviews/LOGIC-001-reviewer-1.json

## Third-party provider runs

Set provider keys only when you intend to run paid/third-party API tests: OPENAI_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY. Never commit credentials.

Run a small paid API experiment only after checking provider pricing and explicitly confirming:

    hahakaar run --provider openai --category logic_trap --limit 2 --confirm-billing
    hahakaar run --provider gemini --category logic_trap --limit 2 --confirm-billing
    hahakaar run --provider claude --category logic_trap --limit 2 --confirm-billing

The `--confirm-billing` gate is mandatory for third-party providers and is checked before any provider request. The CLI stores a dataset SHA-256 digest and caller-supplied dataset version with each record.

Results remain unreviewed by default. Machine triage records descriptive signals only and never assigns correctness scores. The leaderboard includes only records explicitly marked approved with at least two human reviewers and a human overall score from 0 to 4. Mock records are always excluded. See docs/EVALUATION_ENGINE.md.

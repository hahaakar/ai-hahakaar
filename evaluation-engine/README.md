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

## Verbatim provider response capture

A confirmed provider run stores the exact extracted response text in each JSONL record. The `capture` object records the UTC capture time, SHA-256 hashes of the canonical prompt and response, and an allowlisted subset of provider metadata (for example response ID, finish reason, token usage, and model version when returned by the provider). API keys and authorization headers are never stored. The raw provider payload is not retained.

Example single-case run (may incur provider charges; review current pricing first):

    hahakaar run --provider openai --category logic_trap --limit 1 --dataset-version starter-v1 --output results/openai-logic-capture.jsonl --confirm-billing

The record remains `unreviewed`. Capture hashes help detect accidental changes to the stored prompt or response; they do not prove provider authenticity or correctness. Preserve the original JSONL file securely and do not edit the captured response. One run is an observation, not a statistically reliable benchmark. Provider errors are reported without silently substituting mock output.

## Independent human-review workflow

Generate one blank review template per reviewer:

    hahakaar review-template --case-id LOGIC-001 --reviewer-id reviewer-01 --output results/reviews/LOGIC-001-reviewer-01.json
    hahakaar review-template --case-id LOGIC-001 --reviewer-id reviewer-02 --output results/reviews/LOGIC-001-reviewer-02.json

Each reviewer must independently inspect the actual provider response and complete their own JSON file. Replace at least one applicable dimension's `N/A` with a numeric score from 0 to 4, and provide a rationale of at least 10 characters. Keep `N/A` only for dimensions that genuinely do not apply. Do not use synthetic mock output as benchmark evidence.

Aggregate the completed reviews:

    hahakaar review-aggregate --reviews results/reviews/LOGIC-001-reviewer-01.json results/reviews/LOGIC-001-reviewer-02.json --output results/reviews/LOGIC-001-aggregate.json

The command validates review structure, score ranges, rationale, case identity, and reviewer uniqueness. One review returns `awaiting_independent_review`; duplicate reviewer IDs or invalid reviews are rejected; score differences greater than 1 on a dimension return `needs_adjudication`. Consistent reviews return `reviewed_pending_approval`.

**Aggregation never approves publication.** A separate authorised human approval step is required before any provider result can enter the public leaderboard. This CLI command does not create that approval or mutate experiment records.

## Third-party provider runs

Set provider keys only when you intend to run paid/third-party API tests: OPENAI_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY. Never commit credentials.

Run a small paid API experiment only after checking provider pricing and explicitly confirming:

    hahakaar run --provider openai --category logic_trap --limit 2 --confirm-billing
    hahakaar run --provider gemini --category logic_trap --limit 2 --confirm-billing
    hahakaar run --provider claude --category logic_trap --limit 2 --confirm-billing

The `--confirm-billing` gate is mandatory for third-party providers and is checked before any provider request. The CLI stores a dataset SHA-256 digest and caller-supplied dataset version with each record.

Results remain unreviewed by default. Machine triage records descriptive signals only and never assigns correctness scores. The leaderboard includes only records explicitly marked approved with at least two human reviewers and a human overall score from 0 to 4. Mock records are always excluded. See docs/EVALUATION_ENGINE.md.

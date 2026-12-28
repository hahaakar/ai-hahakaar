# HAHAAKAR Evaluation Engine

Python 3.10+, standard-library runtime; pytest is used for tests.

    cd evaluation-engine
    python -m pip install -e .
    python -m pip install pytest
    pytest

Set provider keys only when you intend to run paid/third-party API tests: OPENAI_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY. Never commit credentials.

Run a small paid API experiment only after checking provider pricing and confirming:

    hahakaar run --provider openai --category logic_trap --limit 2 --confirm-billing
    hahakaar run --provider gemini --category logic_trap --limit 2 --confirm-billing
    hahakaar run --provider claude --category logic_trap --limit 2 --confirm-billing
    hahakaar leaderboard

Generate a blank, dimension-based human review form:

    hahakaar review-template --case-id LOGIC-001 --reviewer-id reviewer-1 --output results/reviews/LOGIC-001-reviewer-1.json

Results remain unreviewed by default. Machine triage records descriptive signals only and never assigns correctness scores. The leaderboard includes only records explicitly marked approved with at least two human reviewers and a human overall score from 0 to 4. See docs/EVALUATION_ENGINE.md.

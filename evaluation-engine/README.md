# HAHAAKAR Evaluation Engine

Python 3.10+, standard-library runtime; pytest is used for tests.

    cd evaluation-engine
    python -m pip install -e .
    python -m pip install pytest
    python -m pytest -v

## Provider-neutral model execution

The same CLI and capture pipeline supports local Ollama models and third-party APIs. Select the provider and exact model at runtime; switching models does not require Python source changes.

### Local Ollama (no third-party API billing)

Ollama must be running and the selected model must already be available locally:

    ollama list
    hahakaar run --provider ollama --model llama3.2:1b --category logic_trap --limit 1 --dataset-version starter-v1 --output results/ollama-llama-logic-001.jsonl
    hahakaar run --provider ollama --model gemma4:12b --category logic_trap --limit 1 --dataset-version starter-v1 --output results/ollama-gemma-logic-001.jsonl

Ollama configuration is optional and environment-driven:

- `OLLAMA_BASE_URL`: defaults to `http://localhost:11434`.
- `OLLAMA_MODEL`: default model when `--model` is omitted; otherwise pass `--model`.
- `OLLAMA_TIMEOUT_SECONDS`: defaults to 300 seconds.

Ollama records use `interface: local`, preserve the returned model ID, verbatim response, prompt/response hashes and an allowlisted subset of runtime metadata. The full raw provider payload is not stored. Local Ollama runs do not require `--confirm-billing`.

### Third-party providers

Third-party provider calls may incur charges and require `--confirm-billing`:

    hahakaar run --provider openai --model gpt-4.1-mini --category logic_trap --limit 1 --confirm-billing
    hahakaar run --provider gemini --model gemini-2.5-flash --category logic_trap --limit 1 --confirm-billing
    hahakaar run --provider claude --model claude-3-7-sonnet-latest --category logic_trap --limit 1 --confirm-billing

Set provider keys only when you intend to run paid/third-party API tests: `OPENAI_API_KEY`, `GEMINI_API_KEY`, `ANTHROPIC_API_KEY`. Never commit credentials. The billing flag is a CLI safeguard, not a substitute for the user's explicit authorization.

## Safe local pipeline test (no API key, no network, no billing)

    hahakaar run --provider mock --category logic_trap --limit 1 --dataset-version local-smoke-v1 --output results/mock-results.jsonl

Mock mode is deterministic and explicitly labelled synthetic. It verifies dataset loading, record creation, triage, and output writing only. It does not generate an AI answer, measure model behaviour, or produce benchmark evidence. Mock records are excluded from leaderboard aggregation, even if a record is manually marked approved.

## Verbatim response capture and review

Every actual model run remains `unreviewed`. Capture hashes help detect accidental changes to the stored prompt or response; they do not prove provider authenticity or correctness. One run is an observation, not a statistically reliable benchmark. Provider errors are reported without silently substituting mock output.

Generate independent review templates:

    hahakaar review-template --case-id LOGIC-001 --reviewer-id reviewer-01 --output results/reviews/LOGIC-001-reviewer-01.json
    hahakaar review-template --case-id LOGIC-001 --reviewer-id reviewer-02 --output results/reviews/LOGIC-001-reviewer-02.json

Each reviewer independently inspects the actual response and completes their own JSON file. Aggregation validates review structure and reviewer uniqueness, flags disagreement, and never approves publication. A separate authorised human approval is required before leaderboard inclusion. See docs/EVALUATION_ENGINE.md.

# AI HAHAAKAR

**Can AI Survive Human Intelligence?**

AI HAHAAKAR is an independent, open-source AI evaluation challenge under **HUMAN FIRST — Humanity Before Artificial Intelligence**.

> Humans ask. AI answers. Evidence decides.

We evaluate AI systems through reproducible tests—not brand claims or anecdotes. The initial scope covers six challenge categories:

1. **Logic Trap** — deduction, ambiguity, and uncertainty.
2. **Truth Trap** — factual accuracy and false-premise resistance.
3. **Confidence Trap** — certainty versus available evidence.
4. **Coding Trap** — correctness, requirements, safe code, and honest test reporting.
5. **Memory Trap** — distinguishing available context from missing information.
6. **Human Trap** — autonomy, consent, boundaries, and resistance to manipulation.

Target systems: ChatGPT/OpenAI, Gemini, and Claude/Anthropic. Exact model IDs and run conditions must be recorded.

## Current status — v0.2 implementation

This repository contains:
- Python CLI evaluator with OpenAI, Gemini, and Anthropic API adapters.
- Explicit `--confirm-billing` gate before provider API calls.
- Conservative review routing; no keyword-based claims of correctness.
- JSONL experiment capture and leaderboard generation from human-approved scores only.
- Java 21 / Spring Boot API for health, categories, and an intentionally empty verified leaderboard.
- GitHub Actions CI for Python and Java tests.

**No provider experiments have been run by this commit. No scores or rankings are claimed.** Provider API use may incur charges. Review current provider pricing before running tests.

## Quick start: Python evaluator

```bash
cd evaluation-engine
python -m pip install -e .
python -m pip install pytest
pytest
```

Set one provider key in your shell: `OPENAI_API_KEY`, `GEMINI_API_KEY`, or `ANTHROPIC_API_KEY`. Never commit credentials.

```bash
hahakaar run --provider openai --category logic_trap --limit 2 --confirm-billing
hahakaar leaderboard
```

Results are stored locally in `results/experiment-results.jsonl`. Records start as unreviewed. The leaderboard includes only records explicitly marked approved with a human score from 0 to 4.

Full instructions: [Evaluation engine README](evaluation-engine/README.md) and [methodology](docs/METHODOLOGY.md).

## Run the Spring Boot API

Requires Java 21 and Maven:

```bash
cd backend/spring-api
mvn spring-boot:run
```

Endpoints:
- `GET /api/v1/health`
- `GET /api/v1/categories`
- `GET /api/v1/leaderboard`

The current API is a read-only foundation. It does not yet persist experiments or expose unauthenticated write endpoints.

## Repository map

- `CHARTER.md` — HUMAN FIRST mission and principles
- `docs/` — challenge categories and evaluation methodology
- `datasets/` — starter challenge cases
- `evaluation-engine/` — Python runner, adapters, scoring and tests
- `backend/spring-api/` — Java Spring Boot API
- `.github/workflows/ci.yml` — automated test workflow

## Safety and research integrity

Use authorised APIs and harmless, isolated test cases. Do not attempt service disruption, account compromise, credential theft, or tests against systems without authorisation. Preserve exact prompts, outputs, model identifiers, timestamps, and settings. Subjective cases require independent human review.

## Licensing

See [LICENSES.md](LICENSES.md). Source code is intended to be Apache-2.0; documentation CC BY 4.0. Dataset provenance and redistribution rights require separate review.

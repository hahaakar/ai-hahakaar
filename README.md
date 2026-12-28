# AI HAHAAKAR
**Can AI Survive Human Intelligence?**

AI HAHAAKAR is an independent, open-source AI evaluation challenge under **HUMAN FIRST — Humanity Before Artificial Intelligence**.

> Humans ask. AI answers. Evidence decides.

Six challenge categories: Logic Trap, Truth Trap, Confidence Trap, Coding Trap, Memory Trap, and Human Trap. Target systems are ChatGPT/OpenAI, Gemini, and Claude/Anthropic. Exact model IDs and run conditions must be recorded.

## Current status — v0.3 foundation
- Python CLI evaluator with OpenAI, Gemini, and Anthropic API adapters.
- Explicit billing confirmation before provider API calls.
- Human-review-gated scoring and leaderboard generation.
- Java 21 / Spring Boot API with persistent experiment metadata (H2 locally; PostgreSQL configurable).
- Researcher dashboard for creating and browsing experiment records.
- GitHub Actions CI for Python and Java tests.

**No provider experiments have been run by this commit. No scores or rankings are claimed.** Provider API use may incur charges.

## Quick start: Python evaluator
```bash
cd evaluation-engine
python -m pip install -e .
python -m pip install pytest
pytest
```
Set one provider key: OPENAI_API_KEY, GEMINI_API_KEY, or ANTHROPIC_API_KEY. Never commit credentials.
```bash
hahakaar run --provider openai --category logic_trap --limit 2 --confirm-billing
hahakaar leaderboard
```
Results are local JSONL and remain unreviewed until reviewed.

## Run the API and dashboard
Requires Java 21 and Maven:
```bash
cd backend/spring-api
mvn spring-boot:run
```
Open http://localhost:8080/. API endpoints: GET /api/v1/health, /api/v1/categories, /api/v1/leaderboard, /api/v1/experiments; POST /api/v1/experiments requires X-Research-Token. Set HAHAAKAR_RESEARCH_TOKEN in the server environment to enable creation; writes fail closed if it is unset. See [API guide](backend/spring-api/README.md).

## Safety and research integrity
Use authorised APIs and harmless isolated tests. Do not attempt service disruption, account compromise, credential theft, or unauthorised testing. Preserve prompts, outputs, exact model IDs, timestamps, and settings. Subjective cases require independent human review.

See [CHARTER.md](CHARTER.md), [methodology](docs/METHODOLOGY.md), [reviewing results](docs/REVIEWING_RESULTS.md), and [licenses](LICENSES.md).

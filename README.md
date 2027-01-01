# AI HAHAAKAR
**Don't trust the answer. Challenge the intelligence.**

**Can AI Survive Human Intelligence?**

AI HAHAAKAR is an independent, open-source AI evaluation challenge under **HUMAN FIRST — Humanity Before Artificial Intelligence**.

> Humans ask. AI answers. Evidence decides.

Six challenge categories: Logic Trap, Truth Trap, Confidence Trap, Coding Trap, Memory Trap, and Human Trap. Target systems include commercial providers (OpenAI, Google Gemini, Anthropic Claude) and locally hosted open-weight models.

## Current status — self-hosted migration + intelligent evaluator
- Java 25 (Eclipse Temurin) and Spring Boot 4.2.1.
- Maven 3.10.3 build image; Python 3.14 evaluator environment.
- PostgreSQL 18 and Ollama are available in the local Compose stack.
- Python evaluator adds conservative machine triage, eight human-scored dimensions, review templates, reviewer disagreement detection, and a separate publication-approval gate.
- Existing Java API and experiment dashboard retained; H2 remains the zero-setup default for local API development.
- CI tests Java and Python on GitHub-hosted runners. GitHub-hosted runners are a hosted service.
- No provider experiments have been run and no scores or rankings are claimed.

## Quick start: Python evaluator

    cd evaluation-engine
    python -m pip install -e .
    python -m pip install pytest
    pytest
    hahakaar review-template --case-id LOGIC-001 --reviewer-id reviewer-1 --output ../results/reviews/LOGIC-001-reviewer-1.json

Set a provider key only when you intend to run paid/third-party API tests: OPENAI_API_KEY, GEMINI_API_KEY, or ANTHROPIC_API_KEY. Never commit credentials.

## Run API locally

Requires Eclipse Temurin JDK 25 and Maven 3.10.3:

    cd backend/spring-api
    mvn spring-boot:run

Open http://localhost:8080/. Experiment creation requires server-side HAHAAKAR_RESEARCH_TOKEN and X-Research-Token.

## Self-hosted services

Install Docker Engine or Podman with Compose support, then:

    docker compose -f infrastructure/compose.yaml up -d

PostgreSQL is exposed only on localhost by default. Ollama is local; pull a model separately after reviewing its model card and license. Do not expose inference endpoints publicly without authentication and network controls.

## Model policy
- Commercial providers are optional benchmark targets; API usage can incur charges and must be explicitly enabled.
- Model weights have individual licenses and are not automatically OSI-approved open source.
- Record exact model, quantization, license, runtime and hardware.

## Safety and research integrity

Use authorised APIs and harmless isolated tests. Do not attempt service disruption, account compromise, credential theft, or unauthorised testing. Preserve prompts, outputs, exact model IDs, timestamps, and settings. Subjective cases require independent human review. Only independently reviewed results may appear on the public leaderboard.

See CHARTER.md, docs/METHODOLOGY.md, docs/EVALUATION_ENGINE.md, docs/REVIEWING_RESULTS.md, and LICENSES.md.

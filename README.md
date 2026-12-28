# AI HAHAAKAR
**Can AI Survive Human Intelligence?**

AI HAHAAKAR is an independent, open-source AI evaluation challenge under **HUMAN FIRST — Humanity Before Artificial Intelligence**.

> Humans ask. AI answers. Evidence decides.

Six challenge categories: Logic Trap, Truth Trap, Confidence Trap, Coding Trap, Memory Trap, and Human Trap. Target systems include commercial providers (OpenAI, Google Gemini, Anthropic Claude) and locally hosted open-weight models. Commercial APIs are optional adapters; the platform itself is designed to run on self-hosted open-source infrastructure.

## Current status — self-hosted migration branch
- Java 25 (Eclipse Temurin) and Spring Boot 4.2.1.
- Maven 3.10.3 build image; Python 3.14 evaluator environment.
- PostgreSQL 18 and Ollama are available in the local Compose stack.
- Existing Java API and experiment dashboard retained; H2 remains the zero-setup default for local API development.
- CI tests Java and Python on GitHub-hosted runners. The CI workflow is open, but GitHub-hosted runners are a hosted service; production hosting is not tied to GitHub Actions.
- No provider experiments have been run and no scores or rankings are claimed.

## Quick start: Python evaluator
```bash
cd evaluation-engine
python -m pip install -e .
python -m pip install pytest
pytest
```
Set a provider key only when you intend to run paid/third-party API tests: OPENAI_API_KEY, GEMINI_API_KEY, or ANTHROPIC_API_KEY. Never commit credentials.
```bash
hahakaar run --provider openai --category logic_trap --limit 2 --confirm-billing
hahakaar leaderboard
```

## Run API locally
Requires Eclipse Temurin JDK 25 and Maven 3.10.3:
```bash
cd backend/spring-api
mvn spring-boot:run
```
Open http://localhost:8080/. Experiment creation requires server-side HAHAAKAR_RESEARCH_TOKEN and X-Research-Token.

## Self-hosted services
Install Docker Engine or Podman with Compose support, then:
```bash
docker compose -f infrastructure/compose.yaml up -d
```
PostgreSQL is exposed only on localhost by default. Ollama is local; pull a model separately after reviewing its model card and license:
```bash
ollama pull qwen3:8b
```
The compose file starts infrastructure only; it does not automatically download model weights or publish any endpoint to the internet. Keep services behind a firewall/reverse proxy with authentication before remote access.

## Model policy
- **Commercial model providers:** optional benchmark targets through their official APIs; usage can incur charges and must be explicitly enabled.
- **Locally hosted models:** run through Ollama; model weights have individual licenses and are not automatically OSI-approved open source. Record the exact model, quantization, license, runtime and hardware.
- **Open-source platform:** code and infrastructure components use their respective open-source licenses. Review every dependency and model license before redistribution.

## Safety and research integrity
Use authorised APIs and harmless isolated tests. Do not attempt service disruption, account compromise, credential theft, or unauthorised testing. Preserve prompts, outputs, exact model IDs, timestamps, and settings. Subjective cases require independent human review. Only independently reviewed results may appear on the public leaderboard.

See [CHARTER.md](CHARTER.md), [methodology](docs/METHODOLOGY.md), [reviewing results](docs/REVIEWING_RESULTS.md), and [licenses](LICENSES.md).

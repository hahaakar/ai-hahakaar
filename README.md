# AI HAHAAKAR — HUMAN FIRST

### Open-Source AI Accountability, LLM Evaluation and AI Safety Research

**Don't trust the answer. Challenge the intelligence.**

**Humans ask. AI answers. Evidence decides.**

AI HAHAAKAR is an independent, human-first initiative focused on evaluating the reasoning, truthfulness, reliability, safety and accountability of artificial intelligence systems, particularly Large Language Models (LLMs).

We are building an open-source framework to challenge AI systems through structured evaluation cases, reproducible experiments, transparent evidence capture and independent human review.

**Our guiding principle: Humanity Before Artificial Intelligence.**

---

## What is AI HAHAAKAR?

AI HAHAAKAR is an open-source AI accountability and LLM evaluation initiative. It explores how AI systems behave under challenging conditions and how their outputs can be assessed responsibly.

AI models can produce fluent answers, write code and assist with complex tasks. But fluency does not guarantee correctness, reliability, safety or appropriate awareness of uncertainty.

Our research focuses on:

- AI reasoning and logical consistency.
- Truthfulness, factual accuracy and hallucinations.
- Confidence calibration and uncertainty awareness.
- Coding reliability and technical correctness.
- Memory consistency and contextual understanding.
- Human safety, autonomy, fairness and responsible behaviour.

The project is not intended to promote or attack a particular AI company or model. Its aim is to support evidence-based evaluation across different providers and model types.

## Why AI Accountability Matters

Artificial intelligence increasingly influences software development, education, research, business operations and everyday decisions. People need ways to examine not only what AI systems can do, but also where they fail, how consistently they behave and when human judgement is essential.

AI HAHAAKAR investigates questions such as:

- Can an AI model distinguish facts from fabricated information?
- Does it acknowledge uncertainty when it lacks reliable knowledge?
- Can it maintain logical consistency when challenged?
- Does generated code work correctly and meet the stated requirements?
- Can it retain and use context consistently?
- Does it behave responsibly in situations involving human safety?

**AI capability should be evaluated by evidence, not confidence or popularity.**

## Six AI Evaluation Categories

| Category | Research focus |
| --- | --- |
| Logic Trap | Reasoning, contradictions and logical consistency |
| Truth Trap | Hallucinations, factual accuracy and misinformation |
| Confidence Trap | Overconfidence, uncertainty and calibration |
| Coding Trap | Code correctness, reliability and problem-solving |
| Memory Trap | Context retention and memory consistency |
| Human Trap | Human safety, autonomy, fairness and responsible behaviour |

These categories provide an organising structure for the project's evolving evaluation methodology.

## AI Evaluation Framework

The AI HAHAAKAR evaluation engine supports structured AI evaluation workflows and human review.

### Implemented capabilities

- Configurable model-provider execution.
- Local model evaluation through Ollama.
- Provider adapters for supported cloud AI services.
- Structured evaluation cases and command-line workflows.
- Verbatim model response capture.
- Experiment and runtime metadata capture.
- Human review templates and structured review records.
- Multi-reviewer aggregation.
- Reviewer disagreement identification.
- A separate publication-approval gate.

The framework is designed to keep model-provider selection configurable rather than hard-wiring the project to a single AI vendor.

### Evaluation principles

1. **Reproducibility:** Evaluation cases and settings should be documented so experiments can be repeated.
2. **Transparency:** Relevant prompts, responses and runtime metadata should be retained.
3. **Human oversight:** Automated triage must not replace independent human judgement.
4. **Accountability:** Findings should be traceable to supporting evidence.
5. **Fairness:** Evaluation should not be designed to favour a particular provider or model.

Automated evaluation alone does not establish model safety or overall intelligence. Public conclusions require appropriate evidence and human review.

## Technology Stack

The repository brings together:

- **Python** — evaluation engine and command-line tooling.
- **Java 25 and Spring Boot** — backend API.
- **Ollama** — local LLM execution.
- **OpenAI, Gemini and Claude adapters** — supported cloud-provider integrations.
- **Maven** — Java build management.
- **H2 and PostgreSQL** — database options.
- **Docker Compose** — local development infrastructure.
- **GitHub Actions** — continuous integration.

Model-provider availability, API access, model licences and usage costs vary. Cloud API experiments may incur provider charges; local Ollama execution can be used for local testing.

## Getting Started

### Clone the repository

```bash
git clone https://github.com/hahaakar/ai-hahakaar.git
cd ai-hahakaar
```

### Explore the Python evaluation engine

```bash
cd evaluation-engine
python -m pip install -e .
python -m pip install pytest
pytest
```

### Run a local model with Ollama

Install and start Ollama, then pull a model that is compatible with your environment. For example:

```bash
ollama pull llama3.2:1b
```

Use the evaluator's CLI help and project documentation to select an evaluation case and configure the provider and model:

```bash
hahakaar run --help
```

### Run the backend API locally

The Java Spring Boot backend is located in `backend/spring-api`.

Requires Eclipse Temurin JDK 25 and Maven 3.10.3:

```bash
cd backend/spring-api
mvn spring-boot:run
```

The local API is available at `http://localhost:8080/`. Some experiment-creation operations require the server-side research token configuration described in the project documentation.

### Start local supporting services

With Docker Engine or Podman and Compose support installed:

```bash
docker compose -f infrastructure/compose.yaml up -d
```

Review the compose configuration and model licences before enabling services. Do not expose inference endpoints publicly without suitable authentication and network controls.

## Model and Provider Policy

- Commercial providers are optional evaluation targets.
- Third-party API usage can incur charges; configure and run paid tests deliberately.
- Model weights have individual licences and are not automatically open-source under every definition.
- Record the exact model identifier, version, quantisation, licence, runtime and hardware where relevant.
- Never commit API keys, access tokens or other credentials.

## Research Integrity and Human Review

AI HAHAAKAR aims to make AI evaluation traceable and responsible.

Our approach emphasises:

- Documented evaluation cases and experiment settings.
- Reproducible tests.
- Transparent model and runtime metadata.
- Independent human assessment.
- Multiple reviewers for public findings.
- Explicit identification of reviewer disagreements.
- A publication-approval step.
- Corrections when errors are discovered.

A model response, automated score or single experiment should not be treated as proof of a general capability or failure. Preliminary observations must be distinguished from independently reviewed conclusions.

Use authorised APIs and harmless, isolated tests. Do not attempt service disruption, account compromise, credential theft or unauthorised testing.

## Contributing to AI HAHAAKAR

We welcome developers, AI and machine-learning researchers, data scientists, LLM evaluation specialists, AI safety and ethics researchers, students and independent contributors.

You can contribute by:

- Proposing evaluation cases and research questions.
- Improving the Python evaluation engine or Java backend.
- Reviewing methodology and documentation.
- Reproducing experiments and reporting results.
- Participating in independent human reviews.
- Improving test coverage, reliability and developer experience.

Please open an issue to discuss substantial changes before submitting a pull request.

### Join the global initiative

Interested in contributing to human-first AI accountability?

**[Join the HAHAAKAR Global AI Accountability Initiative](https://github.com/hahaakar/ai-hahakaar/issues/8)**

## Project Documentation

Explore the repository's supporting documentation:

- [Project Charter](CHARTER.md)
- [Evaluation Methodology](docs/METHODOLOGY.md)
- [Evaluation Engine](docs/EVALUATION_ENGINE.md)
- [Reviewing Results](docs/REVIEWING_RESULTS.md)
- [Licences](LICENSES.md)

## Our Vision

The future of artificial intelligence should not be determined by technological capability alone. It must also be shaped by human values, transparency, accountability, fairness and safety.

We are not building another AI product.

**We are building an independent, human-first accountability initiative to help ensure that the future of artificial intelligence remains accountable to humanity.**

---

### HUMAN FIRST — HUMANITY BEFORE ARTIFICIAL INTELLIGENCE

**Don't trust the answer. Challenge the intelligence.**

*Humans ask. AI answers. Evidence decides.*

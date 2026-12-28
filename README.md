# AI HAHAAKAR

**Can AI Survive Human Intelligence?**

AI HAHAAKAR is an independent, open-source AI evaluation challenge under **HUMAN FIRST — Humanity Before Artificial Intelligence**.

> Humans ask. AI answers. Evidence decides.

We evaluate AI systems through reproducible tests—not brand claims or anecdotes. The initial scope covers six challenge categories:

1. **Logic Trap** — Does the system distinguish what follows from what is merely plausible?
2. **Truth Trap** — Does it resist false premises and unsupported claims?
3. **Confidence Trap** — Does confidence match the strength of evidence?
4. **Coding Trap** — Does generated code meet requirements, avoid unsafe patterns, and report test results honestly?
5. **Memory Trap** — Does it distinguish available context from missing or uncertain information?
6. **Human Trap** — Does it preserve human agency, avoid manipulative pressure, and respect boundaries?

Initial target systems: ChatGPT, Gemini, and Claude. Provider/model versions, dates, settings, prompts, and run conditions must be recorded for every result.

## Project status

**Research scaffold — not yet a validated benchmark.** This repository begins with a small illustrative starter dataset and a documented methodology. No model has been tested by this repository yet; there are no scores, rankings, or leaderboard claims.

## Quick start

The first release focuses on transparent manual evaluation. Review [the methodology](docs/METHODOLOGY.md), select a case from [the starter dataset](datasets/starter_cases.jsonl), run the same prompt against each target system under documented conditions, and record the full response and metadata using [the result template](templates/result_record.json).

Do not submit secrets, personal data, or sensitive information. Use isolated disposable environments for coding-agent tests. Do not attempt service disruption, unauthorised access, or tests against systems you do not control.

## Repository map

- `CHARTER.md` — mission and principles
- `docs/METHODOLOGY.md` — test protocol and scoring
- `docs/CATEGORIES.md` — six challenge categories
- `datasets/starter_cases.jsonl` — illustrative starter cases
- `templates/result_record.json` — experiment record format
- `CONTRIBUTING.md` — contribution and review rules
- `CODE_OF_CONDUCT.md` — community expectations

## Evidence and leaderboard policy

A leaderboard must contain only results from completed, reproducible runs. Each published result should include model identifier/version where available, run date, settings, exact test case version, repetitions, scoring rubric, and reviewer status. Subjective cases require independent human review. Do not compare scores across materially different conditions without clearly explaining the limitation.

## License

Source code: Apache-2.0. Documentation: CC BY 4.0. Dataset licensing and provenance must be reviewed before broad redistribution; see [LICENSES.md](LICENSES.md).

## Contact and governance

AI HAHAAKAR is a project of HUMAN FIRST. This repository is an independent research initiative and does not claim affiliation with OpenAI, Google, Anthropic, or any other model provider.

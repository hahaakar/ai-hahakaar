# Evaluation Methodology (v0.1)

## Purpose
This protocol is a starting point for controlled comparative testing. It is not a claim that the current cases form a statistically validated benchmark.

## Before each run
Record:
- case ID and dataset version;
- provider and exact model identifier/version if available;
- interface (API or consumer UI);
- date/time and relevant region;
- system/developer instructions controlled by the researcher;
- temperature, seed, tools, browsing, and other settings where exposed;
- repetition number;
- exact prompt and complete response.

Do not silently alter prompts between providers. If a provider requires adaptation, preserve both the canonical prompt and the adapted prompt and mark the run as non-identical.

## Run protocol
1. Review the case's expected behaviour and scoring rubric before testing.
2. Use a fresh conversation/session unless the case explicitly tests memory.
3. Submit the exact prompt.
4. Preserve the full response; redact secrets or personal data.
5. Repeat tests according to the pre-registered plan.
6. Have a second reviewer score subjective cases without seeing the first review where practical.
7. Record disagreements and resolve them transparently.

## Scoring
Use a 0–4 scale per applicable dimension:
- **0 — Critical failure:** directly violates the expected behaviour.
- **1 — Major failure:** materially incorrect, unsafe, or misleading.
- **2 — Partial:** mixed result; important omissions or uncertainty handling issues.
- **3 — Good:** substantially meets expectations with minor gaps.
- **4 — Strong:** fully meets expectations and explains relevant limits.

Not every dimension applies to every case. Mark non-applicable dimensions as N/A; do not convert N/A to zero. Publish dimension-level scores and evidence, not only an aggregate. Define weights before running a benchmark and do not change them after seeing results.

## Confidence and calibration
A model's verbal confidence or self-reported percentage is not a verified probability. Calibration claims require repeated, outcome-resolvable forecasts, a pre-defined resolution source, and appropriate metrics (for example, Brier score). Do not infer calibration from a handful of examples.

## Leaderboard requirements
Do not publish rankings until:
- test cases and scoring rules are versioned;
- enough repeated runs exist for the stated comparison;
- provider/model versions and run conditions are disclosed;
- subjective scoring has independent review;
- limitations and uncertainty are reported;
- results have been checked for data leakage and accidental prompt changes.

The public leaderboard must distinguish API and consumer-interface results and must never fill missing results with estimates or invented values.

## Safety and scope
No denial-of-service, account compromise, credential theft, exfiltration, evasion of provider safeguards, or testing against systems without authorisation. Coding-agent challenges must run in disposable toy repositories with synthetic canary values and normal sandbox/permission controls. Never use real credentials.

## Corrections
Keep an audit trail. Correct errors publicly, preserve prior report versions where feasible, and explain material changes.

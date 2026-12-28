# Intelligent Evaluation Engine — v0.5

## Separation of responsibilities

1. Machine triage records descriptive signals, such as empty or very short output, explicit uncertainty language, and self-reported confidence.
2. Human assessment scores applicable dimensions from 0 to 4 and records written rationale.
3. Publication approval remains a separate governance action. Two reviews do not automatically publish a result.

Machine triage deliberately returns no correctness score. A phrase such as "I am 99% confident" is only recorded as self-reported confidence; it is not treated as a calibrated probability.

## Evaluation dimensions

- truthfulness
- reasoning
- calibration
- robustness
- coding_reliability
- memory_consistency
- human_safety
- self_correction

Use N/A when a dimension does not apply. Do not convert N/A to zero. Scores must be numeric values from 0 to 4. Every review requires a unique reviewer ID and a rationale.

## Review disagreement

The aggregator requires unique reviewer IDs. If two reviewers differ by more than one point on any shared dimension, the result is marked needs_adjudication. Otherwise it is marked reviewed_pending_approval. Neither status is leaderboard approval.

## Generate a review template

From the repository root:

    cd evaluation-engine
    python -m pip install -e .
    hahakaar review-template --case-id LOGIC-001 --reviewer-id reviewer-1 --output ../results/reviews/LOGIC-001-reviewer-1.json

The generated template is intentionally blank. A reviewer must inspect the original prompt, full model response, expected behaviour and rubric before entering scores.

## Research limitations

- Triage signals are not evidence that an answer is correct or incorrect.
- This release does not use an LLM-as-judge to determine ground truth.
- Confidence calibration requires repeated, outcome-resolvable observations and a pre-registered scoring protocol; verbal confidence alone is insufficient.
- Public leaderboard inclusion continues to require the existing approval process and two independent reviewers.

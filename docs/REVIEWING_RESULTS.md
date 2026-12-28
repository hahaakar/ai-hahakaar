# Reviewing experiment results

Provider runs are written to `results/experiment-results.jsonl` and begin as `unreviewed`.

Before a result is eligible for the generated leaderboard:

1. Two reviewers independently inspect the exact prompt, complete response, case rubric, model/version, and run metadata.
2. Each reviewer records a score from 0 to 4 and a concise rationale. Resolve disagreements and preserve the rationale in the record or a linked review note.
3. Only after the review is complete, update the record's `review` object to include `"reviewer_count": 2`, `"status": "approved"`, and `"overall_score": <agreed score>`.
4. Do not mark a record approved if either reviewer has not actually reviewed it.
5. Regenerate the leaderboard with `hahakaar leaderboard`.

The generator excludes unreviewed records, records with fewer than two reviewers, and scores outside 0–4. It does not claim that two reviewers eliminate bias; publish disagreements and limitations in research reports. Keep the original raw response unchanged.

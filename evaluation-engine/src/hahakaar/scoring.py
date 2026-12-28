"""Conservative scoring: machine triage never substitutes for human review."""


def assess_response(case, response):
    """Return review routing only; no automated correctness claim is made."""
    if not response or not response.strip():
        return {"status": "invalid_empty_response", "automated_score": None,
                "reason": "No response text was captured."}
    return {
        "status": "needs_human_review",
        "automated_score": None,
        "reason": "Starter release does not infer correctness from keyword matching. "
                  "Compare the response with the case's expected behaviour and rubric.",
    }


def leaderboard(records):
    """Aggregate only explicitly approved, human-scored records."""
    totals = {}
    for record in records:
        review = record.get("review", {})
        if review.get("status") != "approved" or review.get("reviewer_count", 0) < 2:
            continue
        provider = record.get("provider")
        score = review.get("overall_score")
        if not provider or not isinstance(score, (int, float)) or not 0 <= score <= 4:
            continue
        bucket = totals.setdefault(provider, {"sum": 0.0, "count": 0})
        bucket["sum"] += score
        bucket["count"] += 1
    return [
        {"provider": provider, "reviewed_cases": data["count"],
         "mean_score": round(data["sum"] / data["count"], 3)}
        for provider, data in sorted(totals.items())
    ]

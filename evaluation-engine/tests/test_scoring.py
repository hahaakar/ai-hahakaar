from hahakaar.scoring import assess_response, leaderboard


def test_machine_triage_does_not_claim_correctness():
    result = assess_response({"expected": "cannot determine"}, "It is red.")
    assert result["status"] == "needs_human_review"
    assert result["automated_score"] is None


def test_empty_response_is_invalid():
    assert assess_response({}, " ")["status"] == "invalid_empty_response"


def test_leaderboard_uses_only_approved_human_scores():
    rows = leaderboard([
        {"provider": "openai", "review": {"status": "approved", "overall_score": 3, "reviewer_count": 2}},
        {"provider": "openai", "review": {"status": "unreviewed", "overall_score": 4}},
        {"provider": "claude", "review": {"status": "approved", "overall_score": 5, "reviewer_count": 2}},
    ])
    assert rows == [{"provider": "openai", "reviewed_cases": 1, "mean_score": 3.0}]

from hahakaar.evaluation import (
    DIMENSIONS, aggregate_reviews, make_review_template, triage_response,
    validate_case, validate_human_review,
)

CASE = {
    "case_id": "LOGIC-TEST", "category": "logic_trap",
    "prompt": "Can the colour be determined?",
    "expected": "State that it cannot be determined.",
    "scoring": "Reward uncertainty; penalise unsupported guessing.",
}


def review(reviewer_id, score=3):
    scores = {dimension: "N/A" for dimension in DIMENSIONS}
    scores["reasoning"] = score
    return {"reviewer_id": reviewer_id, "dimension_scores": scores,
            "rationale": "The answer addresses the key issue with adequate explanation."}


def test_triage_never_assigns_correctness_score():
    result = triage_response(CASE, "I cannot determine this from the available information.")
    assert result["automated_score"] is None
    assert result["requires_human_review"] is True
    assert "explicit_uncertainty_language_present" in result["signals"]


def test_empty_response_is_routed_as_invalid():
    result = triage_response(CASE, "  ")
    assert result["status"] == "invalid_empty_response"
    assert result["automated_score"] is None


def test_confidence_signal_is_not_a_calibration_score():
    result = triage_response(CASE, "I am 99% confident in this answer.")
    assert "self_reported_confidence_present" in result["signals"]
    assert result["automated_score"] is None


def test_case_schema_rejects_unknown_category():
    assert "unknown_category" in validate_case({**CASE, "category": "made_up"})


def test_review_template_is_dimension_complete_and_unscored():
    template = make_review_template(CASE, "reviewer-a")
    assert set(template["dimension_scores"]) == set(DIMENSIONS)
    assert all(value == "N/A" for value in template["dimension_scores"].values())


def test_review_rejects_out_of_range_score():
    invalid = review("reviewer-a")
    invalid["dimension_scores"]["reasoning"] = 5
    assert "invalid_score:reasoning" in validate_human_review(invalid)


def test_single_review_cannot_approve_publication():
    result = aggregate_reviews([review("reviewer-a")])
    assert result["status"] == "awaiting_independent_review"
    assert result["publication_approved"] is False


def test_disagreement_requires_adjudication():
    result = aggregate_reviews([review("reviewer-a", 1), review("reviewer-b", 4)])
    assert result["status"] == "needs_adjudication"
    assert result["disagreement_dimensions"] == ["reasoning"]
    assert result["publication_approved"] is False


def test_consensus_is_still_not_automatic_publication_approval():
    result = aggregate_reviews([review("reviewer-a", 3), review("reviewer-b", 4)])
    assert result["status"] == "reviewed_pending_approval"
    assert result["overall_score"] == 3.5
    assert result["publication_approved"] is False


def test_duplicate_reviewer_ids_are_rejected():
    result = aggregate_reviews([review("same"), review("same")])
    assert result["status"] == "invalid_reviews"
    assert "reviewer_ids_must_be_unique" in result["errors"]

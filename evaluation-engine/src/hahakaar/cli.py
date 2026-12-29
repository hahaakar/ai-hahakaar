"""Command line runner for local and third-party provider experiments."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from .evaluation import aggregate_reviews, make_review_template, triage_response, validate_case
from .providers import generate_mock, generate_with_metadata
from .scoring import leaderboard

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_DATASET = ROOT / "datasets" / "starter_cases.jsonl"
LOCAL_PROVIDERS = {"mock", "ollama"}
BILLABLE_PROVIDERS = {"openai", "gemini", "claude"}


def load_cases(path):
    with open(path, encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def append_jsonl(path, record):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, ensure_ascii=False) + "\n")


def _run(args, parser):
    if args.limit < 1 or args.limit > 100:
        parser.error("--limit must be between 1 and 100.")
    dataset_path = Path(args.dataset)
    try:
        cases = load_cases(dataset_path)
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(f"Cannot read dataset: {exc}")
    if args.category:
        cases = [case for case in cases if case.get("category") == args.category]
    cases = cases[:args.limit]
    if not cases:
        parser.error("No matching challenge cases found.")
    for case in cases:
        problems = validate_case(case)
        if problems:
            parser.error(f"Invalid case {case.get('case_id', '<unknown>')}: {', '.join(problems)}")

    # Only third-party providers require the explicit billing confirmation flag.
    if args.provider in BILLABLE_PROVIDERS and not args.confirm_billing:
        parser.error("Provider calls may incur charges. Re-run with --confirm-billing after reviewing costs.")

    dataset_sha256 = hashlib.sha256(dataset_path.read_bytes()).hexdigest()
    experiment_id = args.experiment_id or str(uuid4())
    for case in cases:
        if args.provider == "mock":
            model, response = generate_mock(case["prompt"], args.model)
            provider_metadata = {}
        else:
            model, response, provider_metadata = generate_with_metadata(
                args.provider, case["prompt"], args.model
            )
        interface = "mock" if args.provider == "mock" else (
            "local" if args.provider in LOCAL_PROVIDERS else "api"
        )
        captured_at = datetime.now(timezone.utc).isoformat()
        record = {
            "schema_version": "0.3",
            "experiment_id": experiment_id,
            "case_id": case["case_id"],
            "dataset_version": args.dataset_version,
            "dataset_sha256": dataset_sha256,
            "provider": args.provider,
            "model_id": model,
            "interface": interface,
            "is_mock": args.provider == "mock",
            "run_timestamp_utc": captured_at,
            "capture": {
                "captured_at_utc": captured_at,
                "prompt_sha256": hashlib.sha256(case["prompt"].encode("utf-8")).hexdigest(),
                "response_sha256": hashlib.sha256(response.encode("utf-8")).hexdigest(),
                "response_metadata": provider_metadata,
                "response_text_is_verbatim": True,
                "raw_provider_payload_stored": False,
            },
            "settings": {
                "system_prompt_controlled": False,
                "temperature": None,
                "max_output_tokens": 1200 if args.provider == "claude" else None,
            },
            "repetition": 1,
            "canonical_prompt": case["prompt"],
            "response": response,
            "triage": triage_response(case, response),
            "review": {"reviewer_count": 0, "status": "unreviewed"},
            "limitations": [
                "Mock output is synthetic and is not a model response."
                if args.provider == "mock" else "Single run; not a statistical benchmark.",
                "Machine triage is descriptive only; human review is required.",
            ] + (["Mock records must not be presented as provider benchmark results."]
                 if args.provider == "mock" else [
                     "Human review required before leaderboard inclusion."
                 ]),
        }
        append_jsonl(args.output, record)
        print(f"Saved {case['case_id']} ({model}; {interface}) -> {args.output}")


def _review_template(args, parser):
    try:
        cases = load_cases(args.dataset)
    except (OSError, json.JSONDecodeError) as exc:
        parser.error(f"Cannot read dataset: {exc}")
    case = next((item for item in cases if item.get("case_id") == args.case_id), None)
    if case is None:
        parser.error(f"Case not found: {args.case_id}")
    try:
        template = make_review_template(case, args.reviewer_id)
    except ValueError as exc:
        parser.error(str(exc))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(template, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote blank human-review template -> {output}")


def _review_aggregate(args, parser):
    reviews = []
    for review_path in args.reviews:
        try:
            review = json.loads(Path(review_path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            parser.error(f"Cannot read review {review_path}: {exc}")
        if not isinstance(review, dict):
            parser.error(f"Review must be a JSON object: {review_path}")
        reviews.append(review)

    case_ids = {review.get("case_id") for review in reviews}
    if len(case_ids) != 1 or None in case_ids or "" in case_ids:
        parser.error("All review files must contain the same non-empty case_id.")
    result = aggregate_reviews(reviews)
    output_record = {
        "schema_version": "0.5",
        "case_id": next(iter(case_ids)),
        "aggregate": result,
        "publication_approved": False,
        "notice": "Aggregation never approves publication. A separate authorised human approval is required.",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(output_record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Review aggregation status: {result['status']} -> {output}")
    if result["status"] == "invalid_reviews":
        parser.exit(2, "Review aggregation failed validation; see output report.\n")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="hahakaar")
    commands = parser.add_subparsers(dest="command", required=True)

    run = commands.add_parser("run", help="Run challenge cases against a selected model provider")
    run.add_argument("--provider", choices=["ollama", "openai", "gemini", "claude", "mock"], required=True)
    run.add_argument("--category")
    run.add_argument("--limit", type=int, default=5)
    run.add_argument("--dataset", default=str(DEFAULT_DATASET))
    run.add_argument("--dataset-version", default="unversioned")
    run.add_argument("--output", default="results/experiment-results.jsonl")
    run.add_argument("--model")
    run.add_argument("--experiment-id")
    run.add_argument("--confirm-billing", action="store_true",
                     help="Required only for third-party provider API usage that may incur charges.")

    review = commands.add_parser("review-template", help="Generate a blank human-review form")
    review.add_argument("--case-id", required=True)
    review.add_argument("--reviewer-id", required=True)
    review.add_argument("--dataset", default=str(DEFAULT_DATASET))
    review.add_argument("--output", required=True)

    aggregate = commands.add_parser(
        "review-aggregate", help="Validate and aggregate independent human-review JSON files"
    )
    aggregate.add_argument("--reviews", nargs="+", required=True,
                           help="Two or more completed human-review JSON files")
    aggregate.add_argument("--output", required=True)

    board = commands.add_parser("leaderboard", help="Build a leaderboard from human-approved records")
    board.add_argument("--input", default="results/experiment-results.jsonl")
    board.add_argument("--output", default="results/leaderboard.json")

    args = parser.parse_args(argv)
    if args.command == "run":
        _run(args, parser)
    elif args.command == "review-template":
        _review_template(args, parser)
    elif args.command == "review-aggregate":
        _review_aggregate(args, parser)
    else:
        records = []
        if Path(args.input).exists():
            records = [json.loads(line) for line in Path(args.input).read_text(encoding="utf-8").splitlines() if line.strip()]
        records = [record for record in records if not record.get("is_mock", False)
                   and record.get("interface") != "mock" and record.get("provider") != "mock"]
        result = {"notice": "Only human-approved, scored provider records are included. Mock records are excluded.",
                  "leaderboard": leaderboard(records)}
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"Wrote {args.output} with {len(result['leaderboard'])} provider rows.")


if __name__ == "__main__":
    main()

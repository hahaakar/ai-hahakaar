"""Command line runner for documented, user-approved experiments."""
import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from .providers import generate
from .scoring import assess_response, leaderboard


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_DATASET = ROOT.parent / "datasets" / "starter_cases.jsonl"


def load_cases(path):
    with open(path, encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def append_jsonl(path, record):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(prog="hahakaar")
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="Run approved challenge cases against a provider")
    run.add_argument("--provider", choices=["openai", "gemini", "claude"], required=True)
    run.add_argument("--category")
    run.add_argument("--limit", type=int, default=5)
    run.add_argument("--dataset", default=str(DEFAULT_DATASET))
    run.add_argument("--output", default="results/experiment-results.jsonl")
    run.add_argument("--model")
    run.add_argument("--confirm-billing", action="store_true",
                     help="Required: provider API usage may incur charges.")
    board = commands.add_parser("leaderboard", help="Build a leaderboard from human-approved records")
    board.add_argument("--input", default="results/experiment-results.jsonl")
    board.add_argument("--output", default="results/leaderboard.json")

    args = parser.parse_args()
    if args.command == "run":
        if not args.confirm_billing:
            parser.error("Provider calls may incur charges. Re-run with --confirm-billing after reviewing costs.")
        if args.limit < 1 or args.limit > 100:
            parser.error("--limit must be between 1 and 100.")
        cases = load_cases(args.dataset)
        if args.category:
            cases = [case for case in cases if case.get("category") == args.category]
        cases = cases[:args.limit]
        if not cases:
            parser.error("No matching challenge cases found.")
        for case in cases:
            model, response = generate(args.provider, case["prompt"], args.model)
            record = {
                "schema_version": "0.2", "case_id": case["case_id"],
                "dataset_version": "0.1", "provider": args.provider,
                "model_id": model, "interface": "api",
                "run_timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "settings": {"system_prompt_controlled": False},
                "repetition": 1, "canonical_prompt": case["prompt"],
                "response": response, "triage": assess_response(case, response),
                "review": {"reviewer_count": 0, "status": "unreviewed"},
                "limitations": ["Single run; not a statistical benchmark.",
                                "Human review required before leaderboard inclusion."]
            }
            append_jsonl(args.output, record)
            print(f"Saved {case['case_id']} ({model}) -> {args.output}")
    else:
        records = []
        if Path(args.input).exists():
            records = [json.loads(line) for line in Path(args.input).read_text(encoding="utf-8").splitlines() if line.strip()]
        result = {"notice": "Only human-approved, scored records are included.",
                  "leaderboard": leaderboard(records)}
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"Wrote {args.output} with {len(result['leaderboard'])} provider rows.")


if __name__ == "__main__":
    main()

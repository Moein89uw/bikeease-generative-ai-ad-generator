"""Run prompt comparison and heuristic evaluation."""

from __future__ import annotations

import argparse

from bikeease_ad_generator.pipeline import run_generation_experiment


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run BikeEase ad-generation experiment.")
    parser.add_argument("--engine", choices=["demo", "huggingface"], default="demo")
    parser.add_argument("--model-name", default="distilgpt2")
    parser.add_argument("--output-dir", default="outputs")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    results = run_generation_experiment(
        output_dir=args.output_dir,
        engine=args.engine,
        model_name=args.model_name,
    )
    print(results[["model", "prompt_type", "bike_name", "overall", "quality_flags"]])


if __name__ == "__main__":
    main()

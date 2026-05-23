"""Generate BikeEase ads from sample campaigns."""

from __future__ import annotations

import argparse
from pathlib import Path

from bikeease_ad_generator.campaigns import sample_campaigns
from bikeease_ad_generator.generator import AdGenerator


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate BikeEase advertisement copy.")
    parser.add_argument("--engine", choices=["demo", "huggingface"], default="demo")
    parser.add_argument("--model-name", default="distilgpt2")
    parser.add_argument("--prompt-type", choices=["baseline", "tuned"], default="tuned")
    parser.add_argument("--output", default="outputs/data/generated_ads.csv")
    return parser.parse_args()


def main() -> None:
    import pandas as pd

    args = parse_args()
    generator = AdGenerator(engine=args.engine, model_name=args.model_name)

    rows = []
    for campaign_id, campaign in enumerate(sample_campaigns, start=1):
        campaign_dict = campaign.to_dict()
        ad_text = generator.generate(campaign_dict, prompt_type=args.prompt_type)
        rows.append(
            {
                "campaign_id": campaign_id,
                "bike_name": campaign.bike_name,
                "prompt_type": args.prompt_type,
                "engine": args.engine,
                "model_name": args.model_name,
                "ad_text": ad_text,
            }
        )

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(output_path, index=False)
    print(f"Saved generated ads to {output_path}")


if __name__ == "__main__":
    main()

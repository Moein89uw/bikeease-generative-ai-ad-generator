"""Reusable analysis pipeline for prompt/model comparison."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd

from .campaigns import Campaign, sample_campaigns
from .evaluator import evaluate_ad, quality_flags
from .generator import AdGenerator


def run_generation_experiment(
    output_dir: str | Path,
    engine: str = "demo",
    model_name: str = "distilgpt2",
    campaigns: Iterable[Campaign] = sample_campaigns,
) -> pd.DataFrame:
    """Generate and score ads for each campaign and prompt type."""
    output_path = Path(output_dir)
    (output_path / "data").mkdir(parents=True, exist_ok=True)
    (output_path / "reports").mkdir(parents=True, exist_ok=True)

    generator = AdGenerator(engine=engine, model_name=model_name)
    rows = []

    model_label = model_name if engine == "huggingface" else "deterministic_demo"

    for campaign_id, campaign in enumerate(campaigns, start=1):
        campaign_dict = campaign.to_dict()
        for prompt_type in ["baseline", "tuned"]:
            ad_text = generator.generate(campaign_dict, prompt_type=prompt_type)
            scores = evaluate_ad(ad_text, campaign_dict)
            flags = quality_flags(ad_text)
            rows.append(
                {
                    "engine": engine,
                    "model": model_label,
                    "prompt_type": prompt_type,
                    "campaign_id": campaign_id,
                    "bike_name": campaign.bike_name,
                    "ad_text": ad_text,
                    "quality_flags": ", ".join(flags) if flags else "none",
                    **scores,
                }
            )

    results = pd.DataFrame(rows)
    results.to_csv(output_path / "data" / "ad_generation_results.csv", index=False)

    summary = (
        results.groupby(["engine", "model", "prompt_type"], dropna=False)[
            ["relevance", "promotion", "cta", "tone", "structure", "penalty", "overall"]
        ]
        .mean()
        .reset_index()
        .sort_values("overall", ascending=False)
    )
    summary.to_csv(output_path / "data" / "prompt_comparison_summary.csv", index=False)

    report = build_markdown_report(results, summary)
    (output_path / "reports" / "ad_generation_report.md").write_text(report, encoding="utf-8")
    return results


def build_markdown_report(results: pd.DataFrame, summary: pd.DataFrame) -> str:
    """Create a concise Markdown report from generation results."""
    best = summary.iloc[0].to_dict()
    examples = (
        results.sort_values("overall", ascending=False)
        .groupby(["model", "prompt_type"], as_index=False)
        .first()[["model", "prompt_type", "bike_name", "overall", "quality_flags", "ad_text"]]
    )

    report = [
        "# BikeEase Advertisement Generation Report",
        "",
        "## Best setup in this run",
        "",
        f"- Model/engine: `{best['model']}` via `{best['engine']}`",
        f"- Prompt type: `{best['prompt_type']}`",
        f"- Average overall score: `{best['overall']:.4f}`",
        "",
        "## Prompt comparison summary",
        "",
        summary.to_markdown(index=False),
        "",
        "## Representative generated ads",
        "",
    ]

    for _, row in examples.iterrows():
        report.extend(
            [
                f"### {row['model']} / {row['prompt_type']} / {row['bike_name']}",
                "",
                f"- Overall score: `{row['overall']}`",
                f"- Quality flags: `{row['quality_flags']}`",
                "",
                str(row["ad_text"]),
                "",
            ]
        )

    report.extend(
        [
            "## Interpretation",
            "",
            "The default deterministic engine is included for reproducibility. It is not a true LLM, "
            "but it lets the repository run in automated tests and demonstrates the input/output "
            "structure. For real local LLM generation, install the optional dependencies and run "
            "the scripts with `--engine huggingface`.",
            "",
            "The heuristic score should not be treated as a substitute for human marketing review. "
            "It is a lightweight way to compare whether outputs mention the right campaign details, "
            "include the promotion, include a call to action, and avoid obvious prompt leakage.",
            "",
        ]
    )

    return "\n".join(report)

# BikeEase Generative AI Advertisement Generator

This repository builds a reproducible Generative AI-style advertisement generation workflow for
BikeEase, a bike rental brand. The project accepts structured campaign inputs, formats them through
prompt templates, generates promotional ad copy, and evaluates the outputs with a lightweight scoring
rubric.

The original assignment asked for an LLM and LangChain-based system that can create BikeEase
advertisements from bike specifications, discount offers, and promotional themes. This GitHub version
keeps that intent but adds a reproducible default mode that does not require downloading large models.

## What the project does

- Accepts structured campaign inputs such as bike type, target audience, features, discount offer,
  marketing theme, tone, and call to action.
- Uses baseline and tuned prompt templates.
- Supports a deterministic demo generator for reproducible runs and tests.
- Supports optional local Hugging Face generation.
- Scores outputs using a simple marketing-quality rubric:
  - relevance,
  - promotion presence,
  - call-to-action presence,
  - tone,
  - structure,
  - prompt-leakage penalty.
- Produces generated ads, comparison tables, and a Markdown report.

## Repository structure

```text
bikeease-generative-ai-ad-generator/
  README.md
  requirements.txt
  requirements-llm.txt
  pyproject.toml
  data/
    sample/
      sample_campaigns.csv
  docs/
    project_brief.md
    archive/
      original_bikeease_generative_ai_ad_project.ipynb
      original_project_brief.docx
  notebooks/
    bikeease_generative_ai_ad_generator.ipynb
  outputs/
    data/
      ad_generation_results.csv
      prompt_comparison_summary.csv
    reports/
      ad_generation_report.md
  scripts/
    generate_ads.py
    evaluate_prompts.py
  src/
    bikeease_ad_generator/
  tests/
```

## Installation

Create and activate a virtual environment, then install the base requirements:

```bash
pip install -r requirements.txt
pip install -e .
```

The editable install step makes the `bikeease_ad_generator` package importable, which is required by the scripts.

For optional real Hugging Face model generation, install:

```bash
pip install -r requirements-llm.txt
```

## Run the reproducible demo

From the repository root:

```bash
python scripts/evaluate_prompts.py
```

This uses the deterministic demo engine, so it runs quickly and does not download model weights.

To generate ads only:

```bash
python scripts/generate_ads.py --prompt-type tuned
```

## Optional: run with a Hugging Face model

After installing `requirements-llm.txt`, run:

```bash
python scripts/evaluate_prompts.py --engine huggingface --model-name distilgpt2
```

You can also try a stronger local instruction model if your machine has enough memory:

```bash
python scripts/evaluate_prompts.py --engine huggingface --model-name TinyLlama/TinyLlama-1.1B-Chat-v1.0
```

Model downloads are not stored in this repository. They should remain in your local Hugging Face cache
or another ignored local model folder.

## Outputs

The default run creates:

```text
outputs/data/ad_generation_results.csv
outputs/data/prompt_comparison_summary.csv
outputs/reports/ad_generation_report.md
```

## Notes on evaluation

The scoring system is intentionally simple. It is useful for comparing prompt/model combinations, but it
does not replace human review. A real marketing workflow should include human approval, brand guidelines,
channel-specific constraints, and A/B testing.

## Data and privacy

This project does not require a private dataset. The included sample campaign inputs are synthetic and
are safe to keep in GitHub.

## License

MIT License.

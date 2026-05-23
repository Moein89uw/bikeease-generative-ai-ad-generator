from bikeease_ad_generator.campaigns import sample_campaigns
from bikeease_ad_generator.evaluator import evaluate_ad, quality_flags
from bikeease_ad_generator.generator import AdGenerator
from bikeease_ad_generator.pipeline import run_generation_experiment


def test_demo_generator_creates_brand_copy():
    generator = AdGenerator(engine="demo")
    campaign = sample_campaigns[0].to_dict()
    text = generator.generate(campaign, prompt_type="tuned")
    assert "BikeEase" in text
    assert campaign["bike_name"] in text
    assert campaign["discount_offer"] in text


def test_evaluator_returns_scores():
    campaign = sample_campaigns[0].to_dict()
    text = "Headline: Ride with BikeEase. Body: Save 15% off and enjoy a smooth city ride. CTA: Book today."
    scores = evaluate_ad(text, campaign)
    assert 0 <= scores["overall"] <= 1
    assert scores["promotion"] == 1.0
    assert scores["cta"] == 1.0


def test_quality_flags_no_error():
    flags = quality_flags("BikeEase makes city rides easy. Book today.")
    assert isinstance(flags, list)


def test_pipeline_writes_outputs(tmp_path):
    results = run_generation_experiment(tmp_path, engine="demo")
    assert not results.empty
    assert (tmp_path / "data" / "ad_generation_results.csv").exists()
    assert (tmp_path / "reports" / "ad_generation_report.md").exists()

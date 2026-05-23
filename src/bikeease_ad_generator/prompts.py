"""Prompt templates used by the advertisement generator."""

from __future__ import annotations

from typing import Dict


BASELINE_PROMPT = """Create a short promotional advertisement for BikeEase.

Bike name: {bike_name}
Bike type: {bike_type}
Target audience: {target_audience}
Features: {features}
Discount offer: {discount_offer}
Marketing theme: {theme}
Tone: {tone}
Call to action: {cta}

Write a catchy ad.
"""


TUNED_PROMPT = """You are a marketing copywriter for BikeEase, a modern bike rental brand.

Write a persuasive, brand-consistent advertisement using the campaign details below.

Campaign details:
- Bike name: {bike_name}
- Bike type: {bike_type}
- Target audience: {target_audience}
- Features: {features}
- Discount offer: {discount_offer}
- Marketing theme: {theme}
- Tone: {tone}
- Call to action: {cta}

Requirements:
1. Write a strong headline.
2. Write 2 to 3 concise body sentences.
3. Highlight customer benefits, not just technical features.
4. Mention the discount offer naturally.
5. End with the call to action.
6. Keep the copy concise and BikeEase-friendly.

Return the result in this format:

Headline:
Body:
CTA:
"""


def render_prompt(template: str, campaign: Dict[str, str]) -> str:
    """Fill a prompt template with campaign values."""
    missing = [key for key in required_campaign_fields() if key not in campaign]
    if missing:
        raise KeyError(f"Campaign is missing required fields: {missing}")
    return template.format(**campaign)


def required_campaign_fields() -> list[str]:
    """Return the required campaign fields."""
    return [
        "bike_name",
        "bike_type",
        "target_audience",
        "features",
        "discount_offer",
        "theme",
        "tone",
        "cta",
    ]

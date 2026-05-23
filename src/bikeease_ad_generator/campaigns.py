"""Campaign schemas and sample campaign inputs."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Dict, List


@dataclass(frozen=True)
class Campaign:
    """Structured inputs used to generate one BikeEase advertisement."""

    bike_name: str
    bike_type: str
    target_audience: str
    features: str
    discount_offer: str
    theme: str
    tone: str
    cta: str

    def to_dict(self) -> Dict[str, str]:
        """Return the campaign as a plain dictionary."""
        return asdict(self)


sample_campaigns: List[Campaign] = [
    Campaign(
        bike_name="CityCruze 7",
        bike_type="urban commuter e-bike",
        target_audience="daily commuters and students",
        features="long battery range, lightweight frame, integrated lights, smooth pedal assist",
        discount_offer="15% off weekend rentals",
        theme="eco-friendly city mobility",
        tone="friendly, energetic, modern",
        cta="Book your ride today",
    ),
    Campaign(
        bike_name="TrailBlaze X",
        bike_type="mountain bike",
        target_audience="adventure riders and weekend explorers",
        features="all-terrain tires, front suspension, durable frame, responsive handling",
        discount_offer="rent for 2 days and get the 3rd day free",
        theme="weekend adventure",
        tone="bold, exciting, action-oriented",
        cta="Reserve your next adventure now",
    ),
    Campaign(
        bike_name="EasyGlide Mini",
        bike_type="compact city bike",
        target_audience="tourists and casual riders",
        features="step-through frame, adjustable seat, basket, easy handling",
        discount_offer="10% off first-time rentals",
        theme="simple sightseeing",
        tone="warm, clear, welcoming",
        cta="Start exploring with BikeEase",
    ),
]

"""Heuristic evaluation for generated marketing copy."""

from __future__ import annotations

import re
from typing import Dict, List


CTA_KEYWORDS = [
    "book",
    "reserve",
    "ride",
    "start",
    "try",
    "explore",
    "unlock",
    "save",
    "rent",
    "today",
    "now",
]

PROMO_KEYWORDS = ["%", "off", "discount", "free", "offer", "deal", "save"]

POSITIVE_MARKETING_WORDS = [
    "easy",
    "smooth",
    "adventure",
    "modern",
    "smart",
    "convenient",
    "freedom",
    "comfort",
    "explore",
    "enjoy",
    "reliable",
    "exciting",
    "perfect",
    "confidence",
    "flexibility",
]

PROMPT_ECHO_PATTERNS = [
    r"create a short promotional advertisement",
    r"your task is to write",
    r"campaign details",
    r"return the result in this format",
    r"bike name:",
    r"bike type:",
    r"target audience:",
    r"discount offer:",
]

OFF_TOPIC_PATTERNS = [
    r"html",
    r"javascript",
    r"github",
    r"python project",
    r"machine learning model",
]


def contains_any(text: str, keywords: List[str]) -> bool:
    """Return true when any keyword appears in the text."""
    lower_text = text.lower()
    return any(keyword.lower() in lower_text for keyword in keywords)


def count_pattern_matches(text: str, patterns: List[str]) -> int:
    """Count how many regex patterns match the text."""
    lower_text = text.lower()
    return sum(bool(re.search(pattern, lower_text)) for pattern in patterns)


def evaluate_ad(text: str, campaign: Dict[str, str]) -> Dict[str, float]:
    """Score one generated advertisement with simple rubric features."""
    lower_text = text.lower()

    relevance_checks = [
        campaign["bike_name"].lower() in lower_text,
        any(word in lower_text for word in campaign["bike_type"].lower().split()[:3]),
        any(word in lower_text for word in campaign["target_audience"].lower().split()[:4]),
        any(word in lower_text for word in campaign["theme"].lower().split()[:3]),
    ]
    relevance = sum(relevance_checks) / len(relevance_checks)

    promotion = 1.0 if contains_any(text, PROMO_KEYWORDS) else 0.0
    cta = 1.0 if contains_any(text, CTA_KEYWORDS) else 0.0
    tone = min(1.0, sum(word in lower_text for word in POSITIVE_MARKETING_WORDS) / 3.0)
    structure = _structure_score(text)

    penalty = min(
        1.0,
        0.25 * count_pattern_matches(text, PROMPT_ECHO_PATTERNS)
        + 0.25 * count_pattern_matches(text, OFF_TOPIC_PATTERNS)
        + (0.25 if len(text.split()) < 12 else 0.0),
    )

    overall = max(
        0.0,
        0.30 * relevance
        + 0.20 * promotion
        + 0.20 * cta
        + 0.15 * tone
        + 0.15 * structure
        - 0.20 * penalty,
    )

    return {
        "relevance": round(relevance, 4),
        "promotion": round(promotion, 4),
        "cta": round(cta, 4),
        "tone": round(tone, 4),
        "structure": round(structure, 4),
        "penalty": round(penalty, 4),
        "overall": round(overall, 4),
    }


def quality_flags(text: str) -> List[str]:
    """Return simple quality warnings for generated text."""
    flags = []
    if count_pattern_matches(text, PROMPT_ECHO_PATTERNS):
        flags.append("prompt_echo")
    if count_pattern_matches(text, OFF_TOPIC_PATTERNS):
        flags.append("off_topic")
    if "bikeease" not in text.lower():
        flags.append("missing_brand")
    if len(text.split()) < 12:
        flags.append("too_short")
    return flags


def _structure_score(text: str) -> float:
    """Score basic readability and structured format."""
    has_headline = "headline" in text.lower()
    has_body = "body" in text.lower()
    has_cta = "cta" in text.lower()
    sentence_count = max(1, text.count(".") + text.count("!") + text.count("?"))

    score = 0.0
    score += 0.4 if has_headline else 0.0
    score += 0.3 if has_body else 0.0
    score += 0.2 if has_cta else 0.0
    score += 0.1 if sentence_count >= 2 else 0.0
    return min(1.0, score)

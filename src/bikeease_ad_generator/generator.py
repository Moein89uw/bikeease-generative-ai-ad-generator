"""Advertisement generation engines.

The default engine is deterministic and lightweight so the repository can run in a
clean environment without downloading language models. Optional Hugging Face
generation is available for local experimentation.
"""

from __future__ import annotations

import re
from typing import Dict, Literal, Optional

from .prompts import BASELINE_PROMPT, TUNED_PROMPT, render_prompt

PromptType = Literal["baseline", "tuned"]
EngineType = Literal["demo", "huggingface"]


class AdGenerator:
    """Generate BikeEase advertising copy from structured campaign details."""

    def __init__(
        self,
        engine: EngineType = "demo",
        model_name: str = "distilgpt2",
        max_new_tokens: int = 160,
        temperature: float = 0.8,
    ) -> None:
        self.engine = engine
        self.model_name = model_name
        self.max_new_tokens = max_new_tokens
        self.temperature = temperature
        self._pipeline = None

        if engine == "huggingface":
            self._pipeline = self._load_huggingface_pipeline()

    def generate(self, campaign: Dict[str, str], prompt_type: PromptType = "tuned") -> str:
        """Generate one advertisement."""
        template = TUNED_PROMPT if prompt_type == "tuned" else BASELINE_PROMPT
        prompt = render_prompt(template, campaign)

        if self.engine == "demo":
            return self._generate_demo(campaign, prompt_type)

        if self.engine == "huggingface":
            if self._pipeline is None:
                raise RuntimeError("Hugging Face pipeline was not loaded.")
            outputs = self._pipeline(
                prompt,
                max_new_tokens=self.max_new_tokens,
                do_sample=True,
                temperature=self.temperature,
                top_p=0.92,
                repetition_penalty=1.08,
                return_full_text=False,
            )
            if not outputs:
                raise RuntimeError("The model returned no output.")
            text = outputs[0].get("generated_text", "")
            return clean_generated_text(text)

        raise ValueError(f"Unsupported engine: {self.engine}")

    def _load_huggingface_pipeline(self):
        try:
            from transformers import pipeline
        except ImportError as exc:
            raise ImportError(
                "Hugging Face generation requires optional dependencies. "
                "Install them with: pip install -r requirements-llm.txt"
            ) from exc

        return pipeline("text-generation", model=self.model_name)

    @staticmethod
    def _generate_demo(campaign: Dict[str, str], prompt_type: PromptType) -> str:
        """Create deterministic ad copy used for demos, tests, and CI."""
        if prompt_type == "baseline":
            return (
                f"Ride smarter with BikeEase and the {campaign['bike_name']}. "
                f"This {campaign['bike_type']} is built for {campaign['target_audience']} "
                f"with {campaign['features']}. Enjoy {campaign['discount_offer']} and "
                f"{campaign['cta']}."
            )

        return (
            f"Headline: Make Every Ride Easier with the {campaign['bike_name']}\n"
            f"Body: Designed for {campaign['target_audience']}, this {campaign['bike_type']} "
            f"brings {campaign['features']} into a {campaign['theme']} experience. "
            f"For a limited time, BikeEase is offering {campaign['discount_offer']}, "
            f"so riders can move through the city with more comfort, flexibility, and confidence.\n"
            f"CTA: {campaign['cta']}."
        )


def clean_generated_text(text: str) -> str:
    """Clean raw LLM output and reduce prompt leakage."""
    text = str(text)

    removal_patterns = [
        r"Create a short promotional advertisement for BikeEase\.?",
        r"You are a marketing copywriter for BikeEase.*?Return the result in this format:",
        r"Campaign details:",
    ]
    for pattern in removal_patterns:
        text = re.sub(pattern, "", text, flags=re.IGNORECASE | re.DOTALL)

    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"(Headline:)(\s*Headline:)+", r"\1", text, flags=re.IGNORECASE)
    text = re.sub(r"(Body:)(\s*Body:)+", r"\1", text, flags=re.IGNORECASE)
    text = re.sub(r"(CTA:)(\s*CTA:)+", r"\1", text, flags=re.IGNORECASE)
    return text

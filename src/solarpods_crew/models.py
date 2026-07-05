"""Structured output schema for the Brand Strategist task."""

from typing import List

from pydantic import BaseModel, Field


class StrategistBrief(BaseModel):
    """Strict schema the Lead Brand Strategist must return.

    Using ``output_pydantic`` on the CrewAI Task guarantees the agent's
    response is parsed into this shape (or CrewAI raises/retries),
    which is what lets downstream agents and code rely on it safely.
    """

    target_audiences: List[str] = Field(
        description="Exactly 3 specific target demographics (e.g., 'Marathon Runners')"
    )
    key_selling_points: List[str] = Field(
        description="Exactly 3 punchy selling points"
    )
    brand_tone: str = Field(
        description="The vibe or tone of voice (e.g., 'Playful and Tech-forward')"
    )
    things_to_avoid: str = Field(
        description="One marketing pitfall to avoid based on past failures in the research"
    )

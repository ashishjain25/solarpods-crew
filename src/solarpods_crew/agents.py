"""The three agents that make up the digital marketing agency."""

import base64
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from crewai import Agent
from crewai.tools import BaseTool
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

IMAGE_MODEL = "gpt-image-1"


def generate_image_from_prompt(prompt: str) -> dict[str, str]:
    """Generate an image from a prompt and return a stable local path if possible."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {"error": "OPENAI_API_KEY is not set."}

    client = OpenAI(api_key=api_key)
    response = client.images.generate(
        model=IMAGE_MODEL,
        prompt=prompt,
        size="1024x1024",
        quality="high",
        n=1,
    )

    if not response or not getattr(response, "data", None):
        return {"error": "Failed to generate image."}

    item = response.data[0]
    image_url = getattr(item, "url", None)
    revised_prompt = getattr(item, "revised_prompt", None)
    if image_url:
        return {
            "image_url": image_url,
            "image_description": revised_prompt or prompt,
        }

    b64_json = getattr(item, "b64_json", None)
    if b64_json:
        output_dir = Path(__file__).resolve().parent.parent / "generated_images"
        output_dir.mkdir(exist_ok=True)
        slug = re.sub(r"[^A-Za-z0-9]+", "-", (revised_prompt or prompt)[:80]).strip("-") or "generated-image"
        file_path = output_dir / f"{slug}-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}.png"
        file_path.write_bytes(base64.b64decode(b64_json))
        return {
            "image_path": str(file_path),
            "image_description": revised_prompt or prompt,
        }

    return {"error": "Image generation completed but no image payload was returned."}


class ImageGeneratorTool(BaseTool):
    """Generate a promotional image from a detailed prompt and return JSON."""

    name: str = "image_generator"
    description: str = (
        "Generate a promotional image from a detailed prompt. Return JSON with "
        "either image_url or image_path and an image_description. Never invent URLs."
    )

    def _run(self, **kwargs: Any) -> str:
        image_description = kwargs.get("image_description")
        if not image_description:
            return json.dumps({"error": "Image description is required."})
        return json.dumps(generate_image_from_prompt(image_description))


def build_agents() -> dict[str, Agent]:
    """Instantiate the Strategist, Copywriter, and Creative Director agents."""

    strategist = Agent(
        role="Lead Brand Strategist",
        goal=(
            "Define the target audience, brand voice, and key selling points "
            "for the new product based on historical research."
        ),
        backstory=(
            "You are a seasoned data-driven marketing guru. You understand "
            "consumer psychology and how to position a product to make it "
            "irresistible to early adopters. You always base your strategies "
            "rigidly on the historical data provided to you."
        ),
        verbose=True,
        allow_delegation=False,
    )

    copywriter = Agent(
        role="Viral Content Creator",
        goal="Craft an engaging, highly-shareable 3-part Twitter/X thread announcing the product.",
        backstory=(
            "You are a witty, trend-setting social media manager known for "
            "creating viral hype campaigns. Your writing is concise, punchy, "
            "and uses emojis perfectly. You know how to translate a formal "
            "structured brand strategy into a compelling narrative."
        ),
        verbose=True,
        allow_delegation=False,
    )

    creative_director = Agent(
        role="Visual Designer & Creative Director",
        goal="Generate a jaw-dropping photorealistic promotional image for the social media campaign.",
        backstory=(
            "You are an award-winning digital artist and creative director. "
            "You excel at taking a brand identity and a marketing message and "
            "translating it into a stunning visual prompt. You return a detailed "
            "image-generation prompt only, never a made-up URL."
        ),
        tools=[ImageGeneratorTool()],
        verbose=True,
        allow_delegation=False,
    )

    return {
        "strategist": strategist,
        "copywriter": copywriter,
        "creative_director": creative_director,
    }

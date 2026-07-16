"""The three tasks executed sequentially by the crew."""

from crewai import Agent, Task

from solarpods_crew.models import StrategistBrief


def build_tasks(
    agents: dict[str, Agent],
    product_idea: str,
    research_context: str,
) -> dict[str, Task]:
    """Build the brief, copy, and design tasks.

    Args:
        agents: dict returned by ``agents.build_agents()``.
        product_idea: short description of the product being launched.
        research_context: grounding text pulled from the vector store.
    """

    brief_task = Task(
        description=(
            f"Analyze the following product idea: {product_idea}.\n"
            "Base your entire strategy on the following historical research "
            "from our database:\n"
            "--------- RESEARCH ---------\n"
            f"{research_context}\n"
            "----------------------------\n"
            "Create the official marketing brief. You must output exactly "
            "according to the required schema."
        ),
        expected_output=(
            "A strict JSON object detailing the target audiences, selling "
            "points, tone, and pitfalls."
        ),
        agent=agents["strategist"],
        output_pydantic=StrategistBrief,
    )

    copy_task = Task(
        description=(
            "Using the structured JSON marketing brief provided by the Lead "
            f"Brand Strategist, write a 3-part Twitter/X thread announcing "
            f"the launch of {product_idea}. The thread must match the Brand "
            "Tone exactly and highlight the Key Selling Points."
        ),
        expected_output=(
            "A 3-part Twitter thread ready for publishing, featuring "
            "engaging text, emojis, and hashtags."
        ),
        agent=agents["copywriter"],
    )

    design_task = Task(
        description=(
            f"Review the {product_idea} concept and the Twitter thread "
            "created by the Copywriter. Create a detailed, photorealistic "
            "image-generation prompt for a sleek product shot. Focus on "
            "realistic lighting and modern aesthetics. Do not invent URLs."
        ),
        expected_output=(
            "A single detailed image-generation prompt paragraph, with no URLs "
            "or fabricated image links."
        ),
        agent=agents["creative_director"],
    )

    return {
        "brief_task": brief_task,
        "copy_task": copy_task,
        "design_task": design_task,
    }

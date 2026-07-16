"""Assembles the agents and tasks into a sequential Crew and runs it."""

from crewai import Crew, Process

from solarpods_crew.agents import build_agents, generate_image_from_prompt
from solarpods_crew.tasks import build_tasks
from solarpods_crew.vectorstore import get_research_context


def run(product_idea: str) -> dict:
    """Run the full SolarPods marketing crew end-to-end.

    Args:
        product_idea: e.g. "SolarPods - truly sustainable, solar-powered
            wireless earbuds".

    Returns:
        A dict with the parsed strategist brief, the tweet thread, and the
        design/image output, so callers (CLI, API, tests) don't need to
        know about CrewAI's internal Task/Output objects.
    """
    research_context = get_research_context(product_idea)

    agents = build_agents()
    tasks = build_tasks(agents, product_idea, research_context)

    launch_crew = Crew(
        agents=[agents["strategist"], agents["copywriter"], agents["creative_director"]],
        tasks=[tasks["brief_task"], tasks["copy_task"], tasks["design_task"]],
        process=Process.sequential,
        verbose=True,
    )

    launch_crew.kickoff()

    brief_output = tasks["brief_task"].output
    brief = (
        brief_output.pydantic.model_dump()
        if hasattr(brief_output, "pydantic") and brief_output.pydantic
        else {"raw": brief_output.raw}
    )

    design_prompt = tasks["design_task"].output.raw or ""
    if not design_prompt:
        design_prompt = (
            f"Photorealistic promotional product shot for {product_idea}. "
            "Modern lighting, realistic textures, premium brand aesthetic, clean composition."
        )

    image_result = generate_image_from_prompt(design_prompt)
    if image_result.get("image_url"):
        design_output = f"Image generated successfully.\n{image_result['image_url']}"
    elif image_result.get("image_path"):
        design_output = f"Image generated successfully. Saved to: {image_result['image_path']}"
    else:
        design_output = (
            "Image generation did not return a usable image asset. "
            f"The prompt was created successfully, but the image tool returned: {image_result.get('error', 'an empty result')}."
        )

    return {
        "brief": brief,
        "tweet_thread": tasks["copy_task"].output.raw,
        "design": design_output,
    }

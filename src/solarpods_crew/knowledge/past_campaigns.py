"""Seed 'historical' case studies used to ground the Strategist agent.

In the notebook these were inline. Pulling them into their own module
makes it obvious where to plug in *real* campaign data later (e.g. load
from a CSV, database, or CRM export instead of this static list).
"""

from langchain_core.documents import Document

PAST_CAMPAIGNS: list[Document] = [
    Document(
        page_content=(
            "Case Study A: EcoBuds. Launched successfully by targeting outdoor "
            "enthusiasts (hikers, runners). Key selling point was 'never charge "
            "at home'. Avoided greenwashing by showing real supply chain data."
        )
    ),
    Document(
        page_content=(
            "Case Study B: GreenSound. Failed launch. Targeted office workers "
            "who didn't care about solar charging. Their marketing sounded too "
            "'preachy' and alienated users."
        )
    ),
    Document(
        page_content=(
            "Case Study C: SunCharge Case. Viral success. Compliance passed "
            "easily because they didn't make false battery claims. Tone was "
            "fun, tech-focused, and pragmatic."
        )
    ),
]

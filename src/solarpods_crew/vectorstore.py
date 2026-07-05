"""Builds a local, in-memory Chroma vector store and retrieves grounding
context for the Strategist agent, exactly as in the Week 5 notebook.
"""

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

from solarpods_crew.knowledge.past_campaigns import PAST_CAMPAIGNS


def get_research_context(product_idea: str, k: int = 2) -> str:
    """Embed past campaign case studies and retrieve the most relevant
    ones for the given product idea.

    Args:
        product_idea: A short description of the product being launched.
        k: How many past campaigns to retrieve.

    Returns:
        A newline-joined string of the retrieved case studies, ready to
        drop into the Strategist's task description.
    """
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vectorstore = Chroma.from_documents(PAST_CAMPAIGNS, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": k})

    history_docs = retriever.invoke(product_idea)
    return "\n".join(doc.page_content for doc in history_docs)

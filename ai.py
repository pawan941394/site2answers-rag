from agno.agent import Agent
from agno.models.google import Gemini

from rag_tool import rag_query


def rag_search(query: str) -> str:
    """Retrieve top matches from local embeddings via rag_tool.rag_query."""
    return rag_query(query)


agent = Agent(
    model=Gemini(
        id="gemini-2.5-flash",
        api_key="AIzaSyAA3AaopDr0FPO6fGNoBLlPqnk9fhorXuI",
    ),
    tools=[rag_search],
)


if __name__ == "__main__":
    user_prompt = input("Enter your question: ")
    agent.print_response(
        f"Use rag_search to answer this question using local embeddings if helpful: {user_prompt}",
        markdown=True,
    )
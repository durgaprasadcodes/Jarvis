import os
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_tavily import TavilySearch

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


@tool
def web_search(query: str) -> dict | str:
    """Search the web for current events, up-to-date facts, docs, or anything outside local context.

    Args:
        query: Specific, concise search query.
    """
    if not TAVILY_API_KEY:
        return "TAVILY_API_KEY was not loaded for Web Search Boss!, Check your .env file and working directory."

    try:
        tavily = TavilySearch(
            tavily_api_key=TAVILY_API_KEY,
            max_results=5,
            search_depth="advanced",
        )
        return tavily.invoke({"query": query})
    except Exception as e:
        return f"Web search failed: {e}"


# print(web_search.invoke({"query": "current wheather details in eluru in english"}))

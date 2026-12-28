import ast
from langchain_community.tools import YouTubeSearchTool
from langchain_core.tools import tool


@tool
def search_you_tube(query: str, urls_count: int = 5) -> list[str]:
    """Search YouTube and return video URLs. Use for tutorials, reviews, demos, or visual guides.

    Args:
        query: Concise search keywords (no operators or URLs).
        urls_count: Max links to return (1-10, default 5).
    """
    raw = YouTubeSearchTool().invoke({"query": f"{query},{urls_count}"})
    try:
        parsed = ast.literal_eval(raw)
        return parsed if isinstance(parsed, list) else []
    except (ValueError, SyntaxError):
        return []

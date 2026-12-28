from langchain_core.tools import tool


@tool
def get_base_path() -> str:
    """Return the default base directory for creating files/folders when no path is specified."""
    return r"C:\Users\rolex\OneDrive\Desktop"

from langchain_core.tools import tool
from langchain_experimental.tools.python.tool import PythonREPLTool


@tool
def run_python_dynamically(code_snippet: str):
    python_tool = PythonREPLTool()
    result = python_tool.invoke(code_snippet)

    return result

from langchain_core.tools import tool
from langchain_experimental.tools.python.tool import PythonREPLTool


@tool(
    description="use this tool to requets the api's when needs to fetch something from api's, must need prepare code snippet with request URL "
)
def run_api_code(code_snippet: str):
    python_tool = PythonREPLTool()
    result = python_tool.invoke(code_snippet)

    return result

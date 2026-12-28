from langchain.tools import tool
from langchain_community.tools import ShellTool

shell = ShellTool()


@tool
def execute_shell_command(command: str) -> str:
    """Run a Windows shell command (CMD/PowerShell) to launch apps, find/creating files, or manage local state.

    Args:
        command: Single-line shell command; avoid destructive or interactive prompts.
    """
    try:
        result = shell.run(command)
        return str(result)
    except Exception as e:
        return f"Shell execution failed: {e}"

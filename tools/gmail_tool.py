from typing import Literal
from langchain_core.tools import tool
from langchain_google_community import GmailToolkit

gmail_tools = GmailToolkit().get_tools()

_TOOLS_BY_NAME = {t.name: t for t in gmail_tools}


@tool
def gmail_action(
    action: Literal["search", "read", "draft", "send"],
    query: str = "",
    message_id: str = "",
    to: str = "",
    subject: str = "",
    body: str = "",
) -> str:
    """Run Gmail operations (search, read, draft, or send). Confirm recipients/body before sending."""
    try:
        if action == "search":
            t = _TOOLS_BY_NAME.get("search_gmail")
            return str(t.invoke({"query": query})) if t else "Search tool unavailable."
        if action == "read":
            t = _TOOLS_BY_NAME.get("get_gmail_message")
            return (
                str(t.invoke({"message_id": message_id}))
                if t
                else "Read tool unavailable."
            )
        if action == "draft":
            t = _TOOLS_BY_NAME.get("create_gmail_draft")
            return (
                str(t.invoke({"to": to, "subject": subject, "body": body}))
                if t
                else "Draft tool unavailable."
            )
        if action == "send":
            t = _TOOLS_BY_NAME.get("send_gmail_message")
            return (
                str(t.invoke({"to": to, "subject": subject, "body": body}))
                if t
                else "Send tool unavailable."
            )

        return f"Unsupported action: {action}"
    except Exception as e:
        return f"Gmail action '{action}' failed: {e}"


toolkit = GmailToolkit()
tools = {t.name: t for t in toolkit.get_tools()}
print("Available tools:", list(tools.keys()))

# 2. Fetch the latest 5 inbox emails
search_tool = tools.get("search_gmail")

results = search_tool.invoke({"query": "in:inbox", "max_results": 5})
print("\nLatest emails:")
for i, msg in enumerate(results, start=1):
    print(f"{i}. {msg}")

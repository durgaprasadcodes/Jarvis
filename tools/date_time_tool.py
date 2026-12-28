from langchain_core.tools import tool
from datetime import datetime, date


@tool(
    description="Get the current system date and time. Use when date or time awareness is required."
)
def get_current_time_and_date():
    return f"Current time is {datetime.now().strftime('%I:%M %p')} and today's date is {date.today()}"

import os
import requests
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
WEB_DATA_API = os.getenv("WEB_DATA_API")


@tool(description="Fetch current weather conditions for a location query.")
def get_weather(query: str) -> dict | str:
    """Get current weather for a location.

    Args:
        query: City or Village name
    """

    if not WEATHER_API_KEY:
        return "WEATHER_API_KEY was not loaded for fetching weather report Boss!, Check your .env file and working directory."

    res = requests.get(
        "https://api.weatherapi.com/v1/current.json",
        params={"key": WEATHER_API_KEY, "q": query},
        timeout=10.0,
    )

    return (
        res.json()
        if res.status_code == 200
        else "Unable fetch the weather report Boss!, Try After Some Time"
    )

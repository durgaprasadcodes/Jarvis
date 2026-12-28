
import pyautogui
import base64
from io import BytesIO

from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate

from agent.groq_llm import chat_with_groq


def screenshot_to_base64URL(max_width: int = 1280) -> str:
    screenshot = pyautogui.screenshot()

    if screenshot.width > max_width:
        ratio = max_width / screenshot.width
        new_height = int(screenshot.height * ratio)
        screenshot = screenshot.resize((max_width, new_height))

    buffer = BytesIO()
    screenshot.save(buffer, format="PNG")

    base64_image = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    buffer.close()

    return f"data:image/png;base64,{base64_image}"


@tool
def analyze_desktop(goal: str) -> str:
    """Use this tool to get the details of desktop screen, when you need to understand the current desktop screen for any purpose."""

    image_url = screenshot_to_base64URL()

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are Jarvis, an intelligent desktop assistant. "
            "Analyze the provided screenshot carefully and answer the user's goal. "
            "Be accurate and concise. If an error is visible, explain its cause and solution."
        ),
        (
            "human",
            [
                {"type": "text", "text": "{goal}"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "{image_url}",
                        "detail": "high"
                    }
                }
            ]
        )
    ])

    chain = prompt | chat_with_groq

    response = chain.invoke({
        "goal": goal,
        "image_url": image_url
    })

    return response.content


if __name__ == "__main__":
    result = analyze_desktop.invoke({
        "goal": "list the files inside the tools folder in this screen shot?"
    })

    print(result)

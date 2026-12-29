import os
import time
import pyautogui
from langchain_core.tools import tool


@tool(description="use this tool to send messages through whatsapp")
def whatsapp_tool(recipient: str, message: str = "", number: int = 1):

    if not recipient:
        return "Recipient is required."

    if not message:
        return "Please provide a message or doc."

    try:
        # Open WhatsApp
        os.startfile("whatsapp:")
        time.sleep(5)

        pyautogui.hotkey("ctrl", "f")
        time.sleep(0.5)

        pyautogui.hotkey("ctrl", "a")
        pyautogui.press("backspace")

        pyautogui.write(recipient, interval=0.1)
        time.sleep(0.05)

        pyautogui.press("enter")
        time.sleep(0.5)

        # Send message
        if message:
            for _ in range(number):
                pyautogui.write(message, interval=0.1)
                pyautogui.press("enter")

        time.sleep(1)

        os.system("taskkill /f /t /im WhatsApp*")

        return f"Message action completed for {recipient}."

    except Exception as e:
        return f"WhatsApp automation failed: {str(e)}"

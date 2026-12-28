import time
import pyautogui
import os
from pathlib import Path
from langchain_core.tools import tool


# @tool(description="use this tool to send messages through whatsapp")
def whatsapp_tool(
    pdf: Path = "", recipient: str = "", message: str = "", number: int = 1
):

    try:
        os.startfile("whatsapp:")
        while True:

            windows = pyautogui.getWindowsWithTitle("WhatsApp")

            if windows:
                windows[0].activate()
                print("WhatsApp is ready!")
                break

            time.sleep(0.5)

    except Exception as e:
        return e.args[1]

    pyautogui.hotkey("ctrl", "f")
    time.sleep(0.3)

    pyautogui.hotkey("ctrl", "a")
    pyautogui.press("backspace")

    pyautogui.write(recipient, interval=0.1)
    time.sleep(0.05)

    pyautogui.press("enter")
    time.sleep(0.5)

    for i in range(number):
        pyautogui.write(message, interval=0.1)
        pyautogui.press("enter")

    return f"Successfully message sent to {recipient} through Whatsapp"


res = whatsapp_tool(recipient="titan", message="HI From Jarvis")
print(res)

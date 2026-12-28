import pyautogui
from datetime import datetime
from pathlib import Path
from langchain_core.tools import tool
from tools.path_tool import get_base_path


@tool(description="Capture a screenshot and save it to disk, returning the file path.")
def take_screen_shot(filename: str | None = None) -> str:
    base_dir = Path(get_base_path.invoke({}))
    base_dir.mkdir(parents=True, exist_ok=True)

    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"

    output_path = base_dir / filename
    if output_path.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        output_path = output_path.with_suffix(".png")

    image = pyautogui.screenshot()
    image.save(output_path)

    return str(output_path)


take_screen_shot.invoke("vs code")

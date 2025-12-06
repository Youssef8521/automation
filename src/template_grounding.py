# src/template_grounding.py
from pathlib import Path
from typing import Optional, Tuple

from botcity.core import DesktopBot

bot = DesktopBot()

# adjust if your structure is different
BASE_DIR = Path(__file__).resolve().parent.parent
RESOURCES_DIR = BASE_DIR / "resources"


def find_icon_by_template(template_name: str = "icon_template.png",
                          label: str = "icon_template",
                          matching: float = 0.97,
                          waiting_ms: int = 5000) -> Optional[Tuple[int, int]]:
    """
    Use BotCity template matching to find the icon on the screen.

    Returns:
        (x, y) from BotCity (top-left or internal anchor of the match),
        or None if not found.
    """
    template_path = RESOURCES_DIR / template_name

    if not template_path.is_file():
        print(f"[TEMPLATE] Template not found at: {template_path}")
        return None

    print(f"[TEMPLATE] Using template: {template_path}")

    # Register the image with BotCity using a label
    bot.add_image(label, str(template_path))

    print("[TEMPLATE] Searching for icon on screen...")
    found = bot.find(
        label=label,
        matching=matching,
        waiting_time=waiting_ms
    )

    if not found:
        print("[TEMPLATE] Icon NOT found on screen.")
        return None

    x = bot.get_last_x()
    y = bot.get_last_y()
    print(f"[TEMPLATE] BotCity match at ({x}, {y}).")

    return x, y

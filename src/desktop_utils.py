import time
import mss
import mss.tools
import pyautogui
from pathlib import Path
from datetime import datetime


pyautogui.FAILSAFE = True
SAFE_MARGIN = 5


def check_failsafe():
    """Exit the script if the mouse is in the top-right corner."""
    x, y = pyautogui.position()
    width, height = pyautogui.size()

    if x >= width - SAFE_MARGIN and y <= SAFE_MARGIN:
        print("[SAFE EXIT] Mouse moved to top-right corner. Stopping automation.")
        raise SystemExit(0)

def show_desktop():
    """Minimize all windows so the desktop is fully visible."""
    hotkey("win", "d")
    wait(0.7)

def take_screenshot(save_path: str = "desktop_latest.png"):
    """Capture the primary monitor and save PNG."""
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        screenshot = sct.grab(monitor)
        mss.tools.to_png(screenshot.rgb, screenshot.size, output=save_path)
    return Path(save_path)


def take_desktop_screenshot(tag: str = "") -> Path:
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_dir = Path.home() / "Desktop" / "tjm-project"
    base_dir.mkdir(parents=True, exist_ok=True)

    filename = base_dir / f"screenshot_{tag}_{ts}.png"
    pyautogui.screenshot(str(filename))
    print(f"[SCREENSHOT] Saved: {filename}")
    return filename


def click_at(x: int, y: int, double = False):
    pyautogui.moveTo(x,y, duration= 0.4)
    if double:
        pyautogui.doubleClick()
    else:
        pyautogui.click()

def type_text(text: str, delay = 0.07):
    pyautogui.write(text, interval= delay)



def hotkey(*keys):
    pyautogui.hotkey(*keys)


def wait(seconds: float):
    time.sleep(seconds)
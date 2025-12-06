
from botcity.core import DesktopBot
import pyautogui
from pathlib import Path
from desktop_utils import wait


ICON_LABEL = "icon_template" 
CLOSE_LABEL = "close_template"
YES_LABEL = "yes_template"
MATCHING_THRESHOLD = 0.80
WAITING_TIME_MS = 5000



def handle_overwrite_popup():
    bot = DesktopBot()
    print("[NOTEPAD] Checking for overwrite popup...")

    found = bot.find(
        label=YES_LABEL,
        matching=MATCHING_THRESHOLD,
        waiting_time=WAITING_TIME_MS
    )

    if not found:
        print("[NOTEPAD] No overwrite popup detected.")
        return

    try:
        region = bot.get_last_match()
    except AttributeError:
        region = found

    x = region.left + region.width // 2
    y = region.top + region.height // 2

    print(f"[NOTEPAD] Overwrite popup detected. Clicking Yes at ({x}, {y})...")
    pyautogui.click(x, y)
    wait(0.5)
    print("[NOTEPAD] Overwrite confirmed.")

def open_notepad_via_icon():
    bot = DesktopBot()

    print("[NOTEPAD] Showing desktop (Win + D)...")
    bot.type_keys(["win", "d"])
    bot.sleep(2)

    print("[NOTEPAD] Searching for icon on screen...")
    found = bot.find(
        label=ICON_LABEL,
        matching=MATCHING_THRESHOLD,
        waiting_time=WAITING_TIME_MS,
    )

    if not found:
        raise RuntimeError("[NOTEPAD] Icon NOT found on screen.")

    try:
        region = bot.get_last_match()
    except AttributeError:
        region = found 

    x = region.left + region.width // 2
    y = region.top + region.height // 2

    print(f"[NOTEPAD] Icon found at ({x}, {y}). Double-clicking...")
    pyautogui.doubleClick(x, y)

    wait(2)
    print("[NOTEPAD] Notepad should now be open.")


def type_in_notepad(text: str):
    print("[NOTEPAD] Clearing old content...")
    pyautogui.hotkey("ctrl", "a")  
    wait(0.1)
    pyautogui.press("backspace")   
    wait(0.1)

    print("[NOTEPAD] Typing text into Notepad...")
    pyautogui.typewrite(text, interval=0.07)

def save_file(filename: str, base_dir: Path):
    base_dir.mkdir(parents=True, exist_ok=True)
    full_path = base_dir / filename

    print(f"[NOTEPAD] Saving file as {full_path}...")
    pyautogui.hotkey('ctrl', 'shift', 's')
    wait(1)
    pyautogui.typewrite(str(full_path))
    wait(0.5)
    pyautogui.press('enter')
    wait(1)

    handle_overwrite_popup()
    wait(1)



def close_notepad():
    print("[NOTEPAD] Closing Notepad...")
    # Alt+F4
    pyautogui.hotkey('alt', 'f4')
    wait(1)

def close_notepad_botcity():

    bot = DesktopBot()
    print("[NOTEPAD] Attempting to close Notepad via close button template...")

    found = bot.find(
        label=CLOSE_LABEL,
        matching=MATCHING_THRESHOLD,
        waiting_time=2000,
    )

    if found:
        try:
            region = bot.get_last_match()
        except AttributeError:
            region = found

        x = region.left + region.width // 2
        y = region.top + region.height // 2

        print(f"[NOTEPAD] Close button found at ({x}, {y}). Clicking...")
        pyautogui.click(x, y)
        wait(1)
        print("[NOTEPAD] Close click sent.")
        return

    # Fallback if image was not matched
    print("[NOTEPAD] Close button template NOT found. Falling back to Alt+F4.")
    pyautogui.hotkey('alt', 'f4')
    wait(1)
    print("[NOTEPAD] Alt+F4 sent.")

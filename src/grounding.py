from pathlib import Path
from typing import Optional, Tuple

from PIL import Image
import pytesseract
from pytesseract import Output

import desktop_utils as du


# again, point to your tesseract.exe
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def _find_word_boxes(label: str, img_path: Path):
    """Return list of (x, y, w, h, conf) for words that match label."""
    img = Image.open(img_path)

    data = pytesseract.image_to_data(
        img,
        output_type=Output.DICT,
        config="--psm 6",
    )

    matches = []
    target = label.lower()

    for i, text in enumerate(data["text"]):
        word = (text or "").strip()
        if not word:
            continue

        if word.lower() == target:
            try:
                conf = float(data["conf"][i])
            except ValueError:
                conf = -1.0

            x = data["left"][i]
            y = data["top"][i]
            w = data["width"][i]
            h = data["height"][i]

            matches.append((x, y, w, h, conf))

    return matches


def ground_icon_by_label(label: str = "Notepad") -> Optional[Tuple[int, int]]:
    """
    Take a screenshot, OCR the icon labels, and return the approximate
    center (x, y) of the icon whose label matches `label`.
    """
    # 1) screenshot
    img_path = du.take_screenshot("desktop_for_grounding.png")

    # 2) find all occurrences of the label word
    matches = _find_word_boxes(label, img_path)

    if not matches:
        print(f"[GROUNDING] No matches for label '{label}'.")
        return None

    # 3) take the match with highest confidence
    x, y, w, h, conf = max(matches, key=lambda m: m[4])
    print(f"[GROUNDING] Best '{label}' at x={x}, y={y}, w={w}, h={h}, conf={conf}")

    # 4) icon center: horizontally center over the text, and move up by ~1.5 text heights
    icon_center_x = x + w // 2
    icon_center_y = y - int(1.5 * h)

    print(f"[GROUNDING] Clicking at approx icon center: ({icon_center_x}, {icon_center_y})")
    return icon_center_x, icon_center_y

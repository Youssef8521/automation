from pathlib import Path

from PIL import Image
import pytesseract
from pytesseract import Output

from desktop_utils import take_screenshot, wait

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def main():
    print("Show desktop (Win + D). Starting in 2 seconds...")
    wait(2)

    img_path: Path = take_screenshot("ocr_debug_desktop.png")
    print(f"Screenshot saved to {img_path}")

    img = Image.open(img_path)

    data = pytesseract.image_to_data(
        img,
        output_type=Output.DICT,
        config="--psm 11 -l eng",  # sparse text, English
    )

    print("Detected words:")
    for i, raw in enumerate(data["text"]):
        word = (raw or "").strip()
        if not word:
            continue
        x = data["left"][i]
        y = data["top"][i]
        w = data["width"][i]
        h = data["height"][i]
        conf = data["conf"][i]
        print(f"{i:3d}: '{word}' at ({x},{y},{w},{h}) conf={conf}")


if __name__ == "__main__":
    main()

from PIL import Image
import pytesseract

def extract_text_from_image(path: str) -> str:
    try:
        image = Image.open(path)
        return pytesseract.image_to_string(image)
    except Exception:
        return ""

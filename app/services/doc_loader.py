from pypdf import PdfReader
from docx import Document
import pandas as pd
from app.core.ocr import extract_text_from_image

def load_text(path: str) -> str:
    if path.endswith(".pdf"):
        reader = PdfReader(path)
        texts = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                texts.append(text)
        return "\n".join(texts)

    if path.endswith(".docx"):
        doc = Document(path)
        return "\n".join(p.text for p in doc.paragraphs)

    if path.endswith(".txt"):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

    if path.endswith(".xlsx"):
        df = pd.read_excel(path)
        return df.to_string()

    if path.endswith((".png", ".jpg", ".jpeg")):
        return extract_text_from_image(path)

    return ""

from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.doc_loader import load_text
from app.services.chunker import chunk_text
from app.core.embeddings import embed_text
from app.core.vector_store import add_document

router = APIRouter()

UPLOAD_DIR = "data/documents"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/")
async def upload_document(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    text = load_text(file_path)

    # ✅ VALIDATION (INSIDE FUNCTION)
    if len(text.strip()) < 50:
        return {
            "message": "Document has insufficient readable content and was not indexed"
        }

    chunks = chunk_text(text)

    if not chunks:
        return {
            "message": "No valid content to index"
        }

    # ✅ EMBED EACH CHUNK
    for chunk in chunks:
        embedding = embed_text([chunk])[0]
        add_document(
            name=file.filename,
            text=chunk,
            embedding=embedding
        )

    return {
        "message": f"Document '{file.filename}' uploaded and indexed successfully",
        "chunks_indexed": len(chunks)
    }

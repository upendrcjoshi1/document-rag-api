from fastapi import APIRouter, HTTPException
from app.core.vector_store import list_documents, delete_document

router = APIRouter()

@router.get("/")
def get_all_documents():
    return {
        "documents": list_documents()
    }

@router.delete("/{doc_name}")
def delete_doc(doc_name: str):
    deleted = delete_document(doc_name)

    if not deleted:
        raise HTTPException(status_code=404, detail="Document not found")

    return {
        "message": f"Document '{doc_name}' and its embeddings were deleted successfully"
    }

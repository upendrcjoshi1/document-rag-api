from fastapi import FastAPI
from app.api.upload import router as upload_router
from app.api.query import router as query_router
from app.api.history import router as history_router
from app.db.session import init_db
from app.api.documents import router as documents_router


app = FastAPI(
    title="Document RAG API",
    description="Strict document-only Q&A system",
    version="1.0.0"
)

init_db()

app.include_router(upload_router, prefix="/upload", tags=["Upload"])
app.include_router(query_router, prefix="/query", tags=["Query"])
app.include_router(history_router, prefix="/history", tags=["History"])
app.include_router(documents_router, prefix="/documents", tags=["Documents"])


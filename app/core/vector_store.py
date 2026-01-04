import faiss
import numpy as np
from app.core.config import EMBEDDING_DIM

index = faiss.IndexFlatIP(EMBEDDING_DIM)

documents = []  # [{name, text, embedding}]

def rebuild_index():
    global index
    index = faiss.IndexFlatIP(EMBEDDING_DIM)

    if documents:
        vectors = np.array([doc["embedding"] for doc in documents])
        index.add(vectors)

def add_document(name, text, embedding):
    documents.append({
        "name": name,
        "text": text,
        "embedding": embedding
    })
    rebuild_index()

def delete_document(doc_name: str) -> bool:
    global documents
    original_len = len(documents)

    documents = [d for d in documents if d["name"] != doc_name]

    if len(documents) == original_len:
        return False  # not found

    rebuild_index()
    return True

def list_documents():
    return list({doc["name"] for doc in documents})

def search(query_embedding, k=1):
    if index.ntotal == 0:
        return [], [], []

    scores, ids = index.search(np.array([query_embedding]), k)
    return scores[0], ids[0], documents

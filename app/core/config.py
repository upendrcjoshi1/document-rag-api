import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
DOC_DIR = os.path.join(DATA_DIR, "documents")
FAISS_DIR = os.path.join(DATA_DIR, "faiss")

EMBEDDING_DIM = 384
RELEVANCE_THRESHOLD = 0.3

os.makedirs(DOC_DIR, exist_ok=True)
os.makedirs(FAISS_DIR, exist_ok=True)

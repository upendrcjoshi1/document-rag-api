# Document RAG API (FastAPI + FAISS + Ollama)

A document-based Question Answering backend built using FastAPI, FAISS, and a local open-source LLM (`mistral:7b-instruct`) via Ollama.

The system allows users to upload documents and ask questions that are answered strictly from the uploaded document content. If the information is not present in the documents, the system explicitly responds that no relevant information was found, ensuring zero hallucination.

---

## Tech Stack

- FastAPI
- FAISS (vector database)
- Ollama (local LLM runtime)
- mistral:7b-instruct (LLM)
- sentence-transformers (MiniLM embeddings)
- SQLite
- Tesseract OCR

---

# Project Setup

## 1. Clone the Repository
```
git clone https://github.com/upendrcjoshi1/document-rag-api.git
cd document-rag-api
```

## 2. Create and Activate Virtual Environment
```
python -m venv .venv
source .venv/bin/activate   # For Windows: .venv\Scripts\activate
```

## 3. Install Dependencies
```
pip install -r requirements.txt
```

## 4. Install OCR Engine (macOS)
```
brew install tesseract
```

## 5. Install and Start Ollama
```
brew install --cask ollama
open -a Ollama
```

Verify Ollama is running:
```
curl http://localhost:11434
```

## 6. Pull LLM Model
```
ollama pull mistral:7b-instruct
```

## 7. Run the Application
### Start the FastAPI Server
```
uvicorn app.main:app --reload
```

The API will be available at:
```
http://127.0.0.1:8000
```

## 8. API Documentation (Swagger)

Once the server is running, open the following in your browser:

**Swagger UI:**  
http://127.0.0.1:8000/docs

**Offline Swagger HTML:**  
- Offline file (in this repo): `docs/swagger.html`  
- Open Offline Docs: https://upendrcjoshi1.github.io/document-rag-api/swagger.html  

This displays the Swagger UI generated from the OpenAPI schema.
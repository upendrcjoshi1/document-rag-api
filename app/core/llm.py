import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral:7b-instruct"

def generate_answer(context: str, question: str) -> str:
    prompt = f"""
You are an AI assistant answering questions STRICTLY from the given resume content.

Rules:
- Use ONLY the information in the context.
- If the answer is not explicitly present, say exactly:
  "No relevant information found in the uploaded documents."
- Do NOT infer or assume anything.

Context (Resume Content):
{context}

Question:
{question}

Instructions:
- If the question asks about companies worked in, list company names exactly as mentioned.
- If multiple companies are present, return them as a comma-separated list.

Answer:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    return response.json()["response"].strip()

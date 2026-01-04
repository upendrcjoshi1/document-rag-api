from app.core.embeddings import embed_text
from app.core.vector_store import search
from app.core.config import RELEVANCE_THRESHOLD
from app.core.llm import generate_answer
from app.schemas.response import QueryResponse, Reference

def answer_question(question: str) -> QueryResponse:
    query_embedding = embed_text([question])[0]
    scores, ids, docs = search(query_embedding, k=3)

    if len(scores) == 0 or float(scores[0]) < RELEVANCE_THRESHOLD:
        return QueryResponse(
            ans="No relevant information found in the uploaded documents.",
            reference=[],
            suggested_question=None
        )

    # 🔑 Build context from top chunks
    seen_docs = {}
    context_chunks = []

    for score, idx in zip(scores, ids):
        if float(score) >= RELEVANCE_THRESHOLD:
            doc = docs[idx]

            context_chunks.append(doc["text"])

            if doc["name"] not in seen_docs:
                seen_docs[doc["name"]] = float(score)

    references = [
        Reference(doc_name=name, relevancy_score=score)
        for name, score in seen_docs.items()
    ]

    context = "\n\n".join(context_chunks)

    # 🔥 LLM CALL
    llm_answer = generate_answer(context, question)

    # 🔒 HARD GUARD (ANTI-HALLUCINATION)
    if "No relevant information found" in llm_answer:
        return QueryResponse(
            ans="No relevant information found in the uploaded documents.",
            reference=[],
            suggested_question=None
        )

    return QueryResponse(
        ans=llm_answer,
        reference=references,
        suggested_question="Do you want more details from these documents?"
    )

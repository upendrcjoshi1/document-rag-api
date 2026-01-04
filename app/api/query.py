from fastapi import APIRouter
from pydantic import BaseModel
from app.services.rag_engine import answer_question
from app.schemas.response import QueryResponse
from app.db.session import SessionLocal
from app.db.models import QAHistory

router = APIRouter()

class Question(BaseModel):
    question: str

@router.post("/", response_model=QueryResponse)
def ask_question(payload: Question):
    db = SessionLocal()

    user_question = payload.question.strip().lower()

    # 🔁 YES handling
    if user_question == "yes":
        last = (
            db.query(QAHistory)
            .order_by(QAHistory.id.desc())
            .first()
        )

        if not last or not last.suggested_question:
            return QueryResponse(
                ans="No previous question to continue from.",
                reference=[],
                suggested_question=None
            )

        user_question = last.suggested_question

    response = answer_question(user_question)

    db.add(
        QAHistory(
            question=user_question,
            answer=response.ans,
            suggested_question=response.suggested_question
        )
    )
    db.commit()
    db.close()

    return response


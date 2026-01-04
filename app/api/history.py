from fastapi import APIRouter
from app.db.session import SessionLocal
from app.db.models import QAHistory

router = APIRouter()

@router.get("/")
def get_history():
    db = SessionLocal()
    data = db.query(QAHistory).all()
    db.close()

    return [
        {"question": row.question, "answer": row.answer}
        for row in data
    ]

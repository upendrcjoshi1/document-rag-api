from sqlalchemy import Column, Integer, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class QAHistory(Base):
    __tablename__ = "qa_history"
    id = Column(Integer, primary_key=True)
    question = Column(Text)
    answer = Column(Text)
    suggested_question = Column(Text, nullable=True)

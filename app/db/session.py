from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.models import Base

engine = create_engine("sqlite:///data/history.db")
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)

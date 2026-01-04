from pydantic import BaseModel
from typing import List, Optional

class Reference(BaseModel):
    doc_name: str
    relevancy_score: float

class QueryResponse(BaseModel):
    ans: str
    reference: List[Reference]
    suggested_question: Optional[str]

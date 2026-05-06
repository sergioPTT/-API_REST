from pydantic import BaseModel
from typing import List, Literal


class KeywordRequest(BaseModel):
    topic: str
    industry: str
    language: str = "es"


class IntentClassification(BaseModel):
    keyword: str
    intent: Literal["informational", "transactional"]


class KeywordResponse(BaseModel):
    seed_keywords: List[str]
    long_tail_keywords: List[str]
    questions: List[str]
    intent_classification: List[IntentClassification]
from pydantic import BaseModel
from typing import List


class FAQ(BaseModel):
    question: str
    answer: str


class FAQRequest(BaseModel):
    article_content: str
    max_questions: int = 5


class FAQResponse(BaseModel):
    faqs: List[FAQ]
    json_ld_schema: str
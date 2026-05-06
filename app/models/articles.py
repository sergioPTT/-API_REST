from pydantic import BaseModel, Field
from typing import List


class ArticleSection(BaseModel):
    heading_level: int = Field(..., ge=2, le=3)  # H2 o H3
    heading: str
    content: str


class ArticleRequest(BaseModel):
    main_keyword: str
    secondary_keywords: List[str] = []
    word_count: int = 1200
    tone: str = "profesional"


class ArticleResponse(BaseModel):
    title: str
    sections: List[ArticleSection]
    keyword_density: dict
    call_to_actions: List[str]
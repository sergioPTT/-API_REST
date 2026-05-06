from pydantic import BaseModel, field_validator
from typing import List


class MetaTitle(BaseModel):
    text: str

    @field_validator("text")
    @classmethod
    def max_60_chars(cls, v: str) -> str:
        if len(v) > 60:
            raise ValueError("Meta title debe tener máximo 60 caracteres")
        return v


class MetaDescription(BaseModel):
    text: str

    @field_validator("text")
    @classmethod
    def max_160_chars(cls, v: str) -> str:
        if len(v) > 160:
            raise ValueError("Meta description debe tener máximo 160 caracteres")
        return v


class MetadataRequest(BaseModel):
    article_title: str
    main_keyword: str
    article_excerpt: str


class MetadataResponse(BaseModel):
    meta_titles: List[MetaTitle]
    meta_descriptions: List[MetaDescription]
from pydantic import BaseModel
from typing import List, Optional


class TwitterContent(BaseModel):
    text: str  


class LinkedInContent(BaseModel):
    text: str


class InstagramContent(BaseModel):
    caption: str


class FacebookContent(BaseModel):
    text: str


class SocialRequest(BaseModel):
    article_title: str
    article_content: str
    target_platforms: List[str]  # ["twitter", "linkedin", "instagram", "facebook"]


class SocialResponse(BaseModel):
    twitter: Optional[TwitterContent] = None
    linkedin: Optional[LinkedInContent] = None
    instagram: Optional[InstagramContent] = None
    facebook: Optional[FacebookContent] = None
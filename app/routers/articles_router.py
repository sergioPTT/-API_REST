from fastapi import APIRouter, HTTPException
from app.models.articles import ArticleRequest, ArticleResponse
from app.services.articles_service import generate_article

router = APIRouter(prefix="/api/articles", tags=["articles"])

@router.post("/generate", response_model=ArticleResponse)
async def generate_article_endpoint(payload: ArticleRequest):
    try:
        return await generate_article(payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
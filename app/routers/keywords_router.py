from fastapi import APIRouter, HTTPException
from app.models.keywords import KeywordRequest, KeywordResponse
from app.services.keywords_service import generate_keywords_service

router = APIRouter(prefix="/api/keywords", tags=["keywords"])


@router.post("/generate", response_model=KeywordResponse)
async def generate_keywords(payload: KeywordRequest):
    try:
        return await generate_keywords_service(payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
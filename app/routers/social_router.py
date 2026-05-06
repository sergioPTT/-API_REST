from fastapi import APIRouter, HTTPException
from app.models.social import SocialRequest, SocialResponse
from app.services.social_service import generate_social_summaries

router = APIRouter(prefix="/api/social", tags=["social"])

@router.post("/summaries", response_model=SocialResponse)
async def social_summaries(payload: SocialRequest):
    try:
        return await generate_social_summaries(payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
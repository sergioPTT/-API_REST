from fastapi import FastAPI
from app.routers.keywords_router import router as keywords_router
from app.routers.social_router import router as social_router
from app.routers.articles_router import router as articles_router

app = FastAPI(
    title="SEO Content API",
    version="1.0.0",
    description="API de generación de contenido SEO usando Azure OpenAI",
)

app.include_router(keywords_router)

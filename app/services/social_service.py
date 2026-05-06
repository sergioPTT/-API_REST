import json
from app.services import client, MODEL
from app.models.social import (
    SocialRequest,
    SocialResponse,
    TwitterContent,
    LinkedInContent,
    InstagramContent,
    FacebookContent,
)

async def generate_social_summaries(payload: SocialRequest) -> SocialResponse:
    system_prompt = """
Eres un experto en copywriting para redes sociales.
Debes generar contenido adaptado a cada plataforma:
- Twitter: máximo 280 caracteres, directo, hashtags relevantes.
- LinkedIn: profesional, 2–4 frases, CTA suave.
- Instagram: estilo storytelling, hashtags, tono emocional.
- Facebook: cercano, explicativo, 2–3 frases.

Responde SIEMPRE en JSON con esta estructura EXACTA:

{
  "twitter": {"text": "..."},
  "linkedin": {"text": "..."},
  "instagram": {"caption": "..."},
  "facebook": {"text": "..."}
}
"""

    user_prompt = f"""
Título del artículo: {payload.article_title}
Contenido del artículo: {payload.article_content}
Plataformas objetivo: {payload.target_platforms}
"""

    try:
        response = await client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.7,
        )
    except Exception as e:
        raise RuntimeError(f"Error llamando a Azure OpenAI: {e}")

    content = response.choices[0].message.content

    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        raise RuntimeError("La respuesta del modelo no es un JSON válido.")

    return SocialResponse(
        twitter=TwitterContent(**data["twitter"]) if "twitter" in data else None,
        linkedin=LinkedInContent(**data["linkedin"]) if "linkedin" in data else None,
        instagram=InstagramContent(**data["instagram"]) if "instagram" in data else None,
        facebook=FacebookContent(**data["facebook"]) if "facebook" in data else None
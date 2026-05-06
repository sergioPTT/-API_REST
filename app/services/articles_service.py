import json
from app.services import client, MODEL
from app.models.articles import ArticleRequest, ArticleResponse, ArticleSection

async def generate_article(payload: ArticleRequest) -> ArticleResponse:
    system_prompt = """
Eres un experto en redacción SEO. Debes generar un artículo completo con:

- Un título H1 optimizado.
- Secciones H2 y H3 bien jerarquizadas.
- Integración natural de keywords (sin keyword stuffing).
- Explicaciones claras y útiles.
- Llamadas a la acción relevantes.
- Respuesta SIEMPRE en JSON con esta estructura EXACTA:

{
  "title": "...",
  "sections": [
    {
      "heading_level": 2,
      "heading": "...",
      "content": "..."
    },
    {
      "heading_level": 3,
      "heading": "...",
      "content": "..."
    }
  ],
  "keyword_density": {
    "main_keyword": 0.0,
    "secondary_keywords": {}
  },
  "call_to_actions": ["...", "..."]
}
"""

    user_prompt = f"""
Main keyword: {payload.main_keyword}
Secondary keywords: {payload.secondary_keywords}
Word count target: {payload.word_count}
Tone: {payload.tone}

Genera un artículo SEO completo siguiendo la estructura indicada.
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

    sections = [ArticleSection(**s) for s in data.get("sections", [])]

    return ArticleResponse(
        title=data.get("title", ""),
        sections=sections,
        keyword_density=data.get("keyword_density", {}),
        call_to_actions=data.get("call_to_actions", []),
    )
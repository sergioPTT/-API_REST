from app.models.keywords import KeywordRequest, KeywordResponse, IntentClassification
from app.services import client, MODEL
import json


async def generate_keywords_service(payload: KeywordRequest) -> KeywordResponse:
    system_prompt = """
Eres un experto en SEO. Debes generar:
- keywords semilla
- keywords long-tail
- preguntas relevantes
- clasificación de intención (informational o transactional)

Responde SIEMPRE en JSON con esta estructura EXACTA:

{
  "seed_keywords": [ "..." ],
  "long_tail_keywords": [ "..." ],
  "questions": [ "..." ],
  "intent_classification": [
    { "keyword": "...", "intent": "informational" },
    { "keyword": "...", "intent": "transactional" }
  ]
}
"""

    user_prompt = f"""
Tema principal: {payload.topic}
Industria: {payload.industry}
Idioma: {payload.language}

Genera:
- 8-12 keywords semilla
- 10-15 long-tail
- 8-10 preguntas
- Clasificación de intención para al menos 10 keywords.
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

    intent_list = [
        IntentClassification(**item)
        for item in data.get("intent_classification", [])
    ]

    return KeywordResponse(
        seed_keywords=data.get("seed_keywords", []),
        long_tail_keywords=data.get("long_tail_keywords", []),
        questions=data.get("questions", []),
        intent_classification=intent_list,
    )
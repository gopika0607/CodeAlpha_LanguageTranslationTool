import os
import httpx

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

LANGUAGES = {
    "en": "en-IN",
    "ta": "ta-IN",
    "hi": "hi-IN"
}


class TranslationRequest(BaseModel):
    text: str
    source: str
    target: str


@app.post("/translate")
async def translate(request: TranslationRequest):

    api_key = os.getenv("SARVAM_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Sarvam API key is missing."
        )

    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter text."
        )

    if len(text) > 500:
        raise HTTPException(
            status_code=400,
            detail="Maximum 500 characters allowed."
        )

    if request.source not in LANGUAGES:
        raise HTTPException(
            status_code=400,
            detail="Invalid source language."
        )

    if request.target not in LANGUAGES:
        raise HTTPException(
            status_code=400,
            detail="Invalid target language."
        )

    if request.source == request.target:
        return {"translated_text": text}

    payload = {
        "input": text,
        "source_language_code": LANGUAGES[request.source],
        "target_language_code": LANGUAGES[request.target],
        "model": "mayura:v1",
        "mode": "formal"
    }

    headers = {
        "api-subscription-key": api_key,
        "Content-Type": "application/json"
    }

    try:
        async with httpx.AsyncClient(timeout=45) as client:
            response = await client.post(
                "https://api.sarvam.ai/translate",
                headers=headers,
                json=payload
            )

            response.raise_for_status()
            result = response.json()

            translated_text = result.get("translated_text")

            if not translated_text:
                raise HTTPException(
                    status_code=502,
                    detail="Translation response is empty."
                )

            return {
                "translated_text": translated_text
            }

    except httpx.HTTPStatusError as error:
        raise HTTPException(
            status_code=error.response.status_code,
            detail=f"Sarvam API error: {error.response.text}"
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Unable to connect to Sarvam API."
        )


app.mount(
    "/",
    StaticFiles(directory="static", html=True),
    name="static"
)

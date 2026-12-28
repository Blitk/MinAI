import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from google import genai
from pydantic import BaseModel, Field, field_validator
from starlette.concurrency import run_in_threadpool

load_dotenv()

app = FastAPI(title="MiniAI", description="Resumidor de textos com IA")
app.mount("/static", StaticFiles(directory="static"), name="static")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


class SummarizeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=20000)

    @field_validator("text")
    @classmethod
    def text_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("O texto não pode estar vazio.")
        return value


class SummarizeResponse(BaseModel):
    summary: str


@app.get("/")
async def home():
    return FileResponse("static/index.html")


@app.post("/summarize", response_model=SummarizeResponse)
async def summarize(payload: SummarizeRequest):
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="A chave da API não foi configurada. Defina GEMINI_API_KEY no arquivo .env.",
        )

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        prompt = (
            "Resuma o texto abaixo em português brasileiro. "
            "Seja claro, fiel às informações e objetivo. "
            "Use no máximo cinco linhas. Não invente informações.\n\n"
            f" TEXTO:\n{payload.text}"
        )
        response = await run_in_threadpool(
            client.models.generate_content,
            model=GEMINI_MODEL,
            contents=prompt,
        )
        summary = (response.text or "").strip()
        if not summary:
            raise RuntimeError("A IA não retornou um resumo.")
        return SummarizeResponse(summary=summary)
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível gerar o resumo. Verifique sua conexão e tente novamente.",
        )

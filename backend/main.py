
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Deloriyan AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://deloriyan.github.io"
    ],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

AI_PROVIDER = os.getenv("AI_PROVIDER", "")
AI_API_KEY = os.getenv("AI_API_KEY", "")
AI_MODEL = os.getenv("AI_MODEL", "")


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=10000)
    history: list[ChatMessage] = Field(default_factory=list)


@app.get("/")
def home():
    return {
        "status": "online",
        "name": "Deloriyan AI"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(data: ChatRequest):
    if not AI_PROVIDER or not AI_API_KEY or not AI_MODEL:
        raise HTTPException(
            status_code=503,
            detail="AI provider is not configured yet."
        )

    raise HTTPException(
        status_code=501,
        detail="AI provider adapter is not implemented yet."
    )

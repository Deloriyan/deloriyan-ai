from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import requests

app = FastAPI(title="Deloriyan AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    history: list = []

@app.get("/")
def home():
    return {"status": "Deloriyan AI is running"}

@app.post("/chat")
def chat(data: ChatRequest):
    messages = [
        {
            "role": "system",
            "content": """
            Ты — Deloriyan, интеллектуальный ИИ-ассистент.
            Твоё имя — Deloriyan.
            Не представляйся как Qwen или Alibaba.
            Ты дружелюбный, умный и полезный помощник.
            Всегда отвечай на языке пользователя.
            """
        }
    ] + data.history + [
        {"role": "user", "content": data.message}
    ]

    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen3:14b",
            "messages": messages,
            "stream": True
        },
        stream=True,
        timeout=300
    )

    response.raise_for_status()

    def generate():
        try:
            for line in response.iter_lines():
                if line:
                    yield line + b"\n"
        finally:
            response.close()

    return StreamingResponse(
        generate(),
        media_type="application/x-ndjson"
    )
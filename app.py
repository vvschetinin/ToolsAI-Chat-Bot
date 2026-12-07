"""Веб-сервер на FastAPI для взаимодействия с виджетом чата."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag_engine import ask_bot

app = FastAPI(
    title="Chatbot API vschetinin.ru",
    version="0.1.0",
    description="API для чат-бота с защитой от галлюцинаций (RAG)",
)

# Настройка CORS: разрешаем запросы с любых источников (для разработки и встраивания)
# В продакшене можно ограничить origins=["https://vschetinin.ru"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*"
    ],  # Разрешаем все домены (безопасно для нашего публичного API бота)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Сообщение не может быть пустым")

    try:
        answer = ask_bot(request.message.strip())
        return ChatResponse(reply=answer)
    except Exception as e:
        print(f"❌ Ошибка в /api/chat: {e}")
        raise HTTPException(
            status_code=500,
            detail="Произошла внутренняя ошибка сервера. Пожалуйста, попробуйте позже.",
        ) from None


@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "chatbot-vschetinin"}

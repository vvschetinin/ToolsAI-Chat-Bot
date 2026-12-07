"""Веб-сервер на FastAPI для взаимодействия с виджетом чата."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_engine import ask_bot

# Инициализация приложения FastAPI
app = FastAPI(
    title="Chatbot API vschetinin.ru",
    version="0.1.0",
    description="API для чат-бота с защитой от галлюцинаций (RAG)",
)


# Модель данных, которую мы ожидаем получить от виджета
class ChatRequest(BaseModel):
    message: str
    # В будущем здесь можно добавить session_id для сохранения истории диалога


# Модель данных, которую мы отправим обратно виджету
class ChatResponse(BaseModel):
    reply: str


@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Принимает сообщение от виджета, обрабатывает через RAG-движок
    и возвращает ответ бота.
    """
    # 1. Базовая валидация: сообщение не должно быть пустым
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Сообщение не может быть пустым")

    try:
        # 2. Вызываем наш проверенный RAG-движок
        answer = ask_bot(request.message.strip())

        # 3. Возвращаем ответ в формате JSON
        return ChatResponse(reply=answer)

    except Exception as e:
        # В случае ошибки логируем её и возвращаем безопасный ответ для пользователя
        print(f"❌ Ошибка в /api/chat: {e}")
        raise HTTPException(
            status_code=500,
            detail="Произошла внутренняя ошибка сервера. Пожалуйста, попробуйте позже.",
        )


@app.get("/health")
async def health_check():
    """Эндпоинт для проверки работоспособности сервера (используется хостингом)."""
    return {"status": "ok", "service": "chatbot-vschetinin"}

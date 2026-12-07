"""Движок RAG: поиск по базе знаний и генерация ответа через YandexGPT."""

import httpx

from config import settings
from embedding_client import get_query_embedding
from knowledge_base import search


def search_context(query: str, top_k: int = 2) -> str:
    """Ищет наиболее релевантные фрагменты в базе знаний по запросу."""
    # 1. Превращаем вопрос пользователя в вектор
    query_vector = get_query_embedding(query)

    # 2. Выполняем поиск по JSON-базе
    results = search(query_vector, top_k)

    # 3. Собираем найденные тексты в один блок для передачи в LLM
    context_parts = []
    for i, item in enumerate(results, 1):
        context_parts.append(f"[Источник {i}]: {item['text']}")

    return "\n\n".join(context_parts) if context_parts else "Информация не найдена."


def generate_answer(query: str, context: str) -> str:
    """Отправляет запрос в YandexGPT с жёсткими ограничениями против галлюцинаций."""
    url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"

    headers = {
        "Authorization": f"Api-Key {settings.yandex_api_key.strip()}",
        "x-folder-id": settings.folder_id.strip(),
        "Content-Type": "application/json",
    }

    # Строгий системный промпт — главный инструмент защиты от галлюцинаций
    system_prompt = (
        "Ты — виртуальный помощник веб-разработчика Владлена Щетинина. "
        "Твоя задача — отвечать на вопросы посетителей сайта vschetinin.ru. "
        "ОТВЕЧАЙ СТРОГО НА ОСНОВЕ ПРЕДОСТАВЛЕННОГО КОНТЕКСТА. "
        "Запрещено: выдумывать цены, сроки, гарантировать "
        "конкретные бизнес-результаты или обсуждать темы, не связанные "
        "с услугами (лендинги, FAQ-боты, квизы, копирайтинг). "
        "Если в контексте нет ответа на вопрос, вежливо скажи: "
        "'К сожалению, у меня нет точной информации по этому вопросу. "
        "Рекомендую оставить заявку на личную консультацию — "
        "Владлен лично всё расскажет.' "
        "Отвечай кратко, по-деловому и дружелюбно."
    )

    payload = {
        "modelUri": f"gpt://{settings.folder_id.strip()}/yandexgpt/latest",
        "completionOptions": {
            "stream": False,
            "temperature": 0.2,
            "maxTokens": "500",
        },
        "messages": [
            {"role": "system", "text": system_prompt},
            {
                "role": "user",
                "text": f"Контекст:\n{context}\n\nВопрос пользователя: {query}",
            },
        ],
    }

    with httpx.Client() as client:
        response = client.post(url, headers=headers, json=payload, timeout=15.0)
        response.raise_for_status()
        return response.json()["result"]["alternatives"][0]["message"]["text"]


def ask_bot(query: str) -> str:
    """Полный цикл RAG: поиск релевантного контекста + генерация ответа."""
    context = search_context(query)
    return generate_answer(query, context)

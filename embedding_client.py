"""Модуль для получения векторных представлений текста через YandexGPT."""

import httpx

from config import settings


def get_doc_embedding(text: str) -> list[float]:
    """Векторизует документ (фрагмент базы знаний). Используется при наполнении БД."""
    return _get_embedding(text, "text-search-doc")


def get_query_embedding(text: str) -> list[float]:
    """Векторизует поисковый запрос (вопрос пользователя). Используется в RAG."""
    return _get_embedding(text, "text-search-query")


def _get_embedding(text: str, model_type: str) -> list[float]:
    """Внутренняя функция для отправки запроса к API эмбеддингов."""
    url = "https://llm.api.cloud.yandex.net/foundationModels/v1/textEmbedding"

    api_key = settings.yandex_api_key.strip()
    folder_id = settings.folder_id.strip()

    headers = {
        "Authorization": f"Api-Key {api_key}",
        "x-folder-id": folder_id,
        "Content-Type": "application/json",
    }

    payload = {
        "modelUri": f"emb://{folder_id}/{model_type}/latest",
        "text": text,
    }

    with httpx.Client() as client:
        response = client.post(url, headers=headers, json=payload, timeout=15.0)
        response.raise_for_status()
        return response.json()["embedding"]

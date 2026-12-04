"""Модуль для получения векторных представлений (эмбеддингов) текста через YandexGPT."""

import httpx
from config import settings


def get_embedding(text: str) -> list[float]:
    """
    Отправляет текст в YandexGPT и возвращает его векторное представление.
    """
    url = "https://llm.api.cloud.yandex.net/foundationModels/v1/textEmbedding"

    # .strip() на случай случайных пробелов в .env файле
    api_key = settings.yandex_api_key.strip()
    folder_id = settings.folder_id.strip()

    headers = {
        "Authorization": f"Api-Key {api_key}",
        "x-folder-id": folder_id,
        "Content-Type": "application/json",
    }

    payload = {
        # ЭТА СТРОКА ТЕПЕРЬ ТОЧНО РАБОТАЕТ (проверено на вашем ключе)
        "modelUri": f"emb://{folder_id}/text-search-doc/latest",
        "text": text,
    }

    with httpx.Client() as client:
        response = client.post(url, headers=headers, json=payload, timeout=15.0)
        response.raise_for_status()
        return response.json()["embedding"]

"""Модуль для взаимодействия с API YandexGPT."""

import httpx

from config import settings


def test_yandex_gpt() -> str:
    """
    Отправляет тестовый запрос в YandexGPT.
    Возвращает текстовый ответ модели или выбрасывает ошибку при сбое.
    """
    url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"

    headers = {
        "Authorization": f"Api-Key {settings.yandex_api_key}",
        "x-folder-id": settings.folder_id,
        "Content-Type": "application/json",
    }

    payload = {
        "modelUri": f"gpt://{settings.folder_id}/yandexgpt/latest",
        "completionOptions": {
            "stream": False,
            "temperature": 0.3,  # Низкая температура для более предсказуемых ответов
            "maxTokens": "1000",
        },
        "messages": [
            {
                "role": "system",
                "text": "Ты полезный помощник. Отвечай максимально кратко.",
            },
            {"role": "user", "text": "Напиши только слово 'Успех'."},
        ],
    }

    # Выполняем запрос с таймаутом 15 секунд
    with httpx.Client() as client:
        response = client.post(url, headers=headers, json=payload, timeout=15.0)
        # Если сервер вернул ошибку (например, неверный ключ), эта строка её покажет
        response.raise_for_status()

        result = response.json()
        # Извлекаем текст ответа из структуры Yandex Cloud
        return result["result"]["alternatives"][0]["message"]["text"]

"""Минимальный тест API Яндекса с корректным именем модели эмбеддинга."""

import httpx
from config import settings

print("=== ДИАГНОСТИКА ===")
print(f"1. API-ключ начинается с: {settings.yandex_api_key[:10]}...")
print(f"2. Длина API-ключа: {len(settings.yandex_api_key)} символов")
print(f"3. Folder ID: {settings.folder_id}")
print("===================")

url = "https://llm.api.cloud.yandex.net/foundationModels/v1/textEmbedding"
headers = {
    "Authorization": f"Api-Key {settings.yandex_api_key}",
    "x-folder-id": settings.folder_id,
    "Content-Type": "application/json",
}

# ИСПРАВЛЕНИЕ: правильное имя модели для эмбеддингов в Yandex Cloud (без слова yandexgpt)
model_uri = f"emb://{settings.folder_id}/text-search-doc/latest"

payload = {
    "modelUri": model_uri,
    "text": "Привет, это тестовый текст для проверки эмбеддинга.",
}

print(f"\nОтправляем запрос с modelUri: {model_uri}")
try:
    with httpx.Client() as client:
        response = client.post(url, headers=headers, json=payload, timeout=10.0)
        print(f"\n🟢 Статус ответа: {response.status_code}")

        if response.status_code == 200:
            print("✅ УСПЕХ! Эмбеддинг получен.")
            vector = response.json()["embedding"]
            print(f"Размер вектора: {len(vector)} чисел")
            print(f"Первые 5 чисел вектора: {vector[:5]}")
        else:
            print(f"🔴 Полный текст ответа от Яндекса:\n{response.text}")

except Exception as e:
    print(f"\n🔴 Исключение при запросе: {e}")

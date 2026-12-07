"""Скрипт для инициализации и наполнения локальной базы знаний LanceDB."""

from pathlib import Path

import lancedb

from embedding_client import get_doc_embedding


def setup_db() -> None:
    """Читает текст, разбивает на фрагменты, получает эмбеддинги
    и сохраняет их в локальную базу LanceDB."""
    content_path = Path("site_content.txt")
    if not content_path.exists():
        print(f"❌ Ошибка: файл {content_path} не найден!")
        return

    # 1. Читаем текст и разбиваем на абзацы
    text = content_path.read_text(encoding="utf-8")
    chunks = [chunk.strip() for chunk in text.split("\n") if len(chunk.strip()) > 30]

    print(f"Найдено {len(chunks)} смысловых фрагментов для обработки.")

    # 2. Подключаемся к LanceDB (создаст папку lancedb_data в корне проекта)
    db = lancedb.connect("./lancedb_data")

    # 3. Формируем данные для записи
    data = []
    for i, chunk in enumerate(chunks):
        print(f"Обрабатываем фрагмент {i + 1}/{len(chunks)}... (запрос к API)")
        try:
            vector = get_doc_embedding(chunk)
            data.append({"id": i, "text": chunk, "vector": vector})
        except Exception as e:
            print(f"⚠️ Ошибка при обработке фрагмента {i + 1}: {e}")

    # 4. Защита от пустого списка при массовом сбое API
    if not data:
        print(
            "❌ Критическая ошибка: не удалось получить ни одного вектора. "
            "Проверьте API-ключ и модель."
        )
        return

    # 5. Создаём или перезаписываем таблицу в базе данных
    db.create_table("site_knowledge", data=data, mode="overwrite")
    print("\n✅ База знаний успешно создана!")
    print(f"Сохранено фрагментов: {len(data)}")
    print("Данные сохранены в папке: ./lancedb_data")


if __name__ == "__main__":
    setup_db()

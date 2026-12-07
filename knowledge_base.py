"""Простое JSON-хранилище базы знаний с векторным поиском."""

import json
import math
from pathlib import Path

DB_PATH = Path("knowledge_base.json")


def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:
    """Вычисляет косинусное сходство между двумя векторами."""
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    magnitude1 = math.sqrt(sum(a * a for a in vec1))
    magnitude2 = math.sqrt(sum(b * b for b in vec2))
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    return dot_product / (magnitude1 * magnitude2)


def save_knowledge_base(data: list[dict]) -> None:
    """Сохраняет базу знаний в JSON-файл."""
    DB_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"✅ База знаний сохранена в {DB_PATH}")


def load_knowledge_base() -> list[dict]:
    """Загружает базу знаний из JSON-файла."""
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"База знаний не найдена: {DB_PATH}. "
            "Запустите setup_knowledge_base.py для создания."
        )
    return json.loads(DB_PATH.read_text(encoding="utf-8"))


def search(query_vector: list[float], top_k: int = 2) -> list[dict]:
    """Ищет top_k наиболее похожих фрагментов по косинусному сходству."""
    data = load_knowledge_base()
    scored = []
    for item in data:
        sim = cosine_similarity(query_vector, item["vector"])
        scored.append((sim, item))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in scored[:top_k]]

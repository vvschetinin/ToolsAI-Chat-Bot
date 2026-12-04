"""Точка входа для проверки интеграции с YandexGPT."""

from llm_client import test_yandex_gpt


def main() -> None:
    """Тестирует связь с нейросетью."""
    print("Отправляем тестовый запрос в YandexGPT...")
    try:
        answer = test_yandex_gpt()
        print(f"Ответ нейросети: {answer}")
    except Exception as e:
        print(f"Ошибка при обращении к YandexGPT: {e}")


if __name__ == "__main__":
    main()

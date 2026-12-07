"""Точка входа для локального тестирования RAG-бота."""

from rag_engine import ask_bot


def main() -> None:
    """Запускает интерактивный чат с ботом в терминале."""
    print("🤖 Бот запущен! (Введите 'выход' или 'quit' для остановки)")
    print(
        "Попробуйте спросить: 'Какие услуги вы предоставляете?' "
        "или 'Делаете ли вы квизы?'\n"
    )

    while True:
        try:
            user_input = input("Вы: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ["выход", "quit", "exit"]:
                print("Бот завершил работу. До свидания!")
                break

            print("Бот печатает...", end="\r")
            answer = ask_bot(user_input)
            print(f"Бот: {answer}\n")

        except KeyboardInterrupt:
            print("\nБот завершил работу. До свидания!")
            break
        except Exception as e:
            print(f"\n❌ Произошла ошибка: {e}\n")


if __name__ == "__main__":
    main()

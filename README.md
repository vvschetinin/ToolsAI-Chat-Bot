# chatbot-vschetinin

Веб-чат-бот для сайта vschetinin.ru с RAG и защитой от галлюцинаций.

## Быстрый старт

```bash
uv sync
uv run python main.py
uv run ruff check .
uv run ruff format .
uv run pytest

```

## Шаг 8. Финальная проверка

Выполните все команды последовательно:

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pytest -v
uv run python main.py
```

## Стартовая структура проекта

```text
chatbot-vschetinin/
├── .gitignore
├── .python-version
├── .venv/ # создаётся uv (не коммитить)
├── main.py
├── pyproject.toml
├── README.md
├── uv.lock
├── data.txt # появляется при первом запуске
└── tests/
└── test_main.py
```

## Структура проекта Этап 4

```text
chatbot-vschetinin/
├── .env                      # Секреты (YANDEX_API_KEY, FOLDER_ID)
├── .gitignore
├── .python-version
├── config.py                 # Загрузка переменных окружения
├── embedding_client.py       # Векторизация текста через YandexGPT
├── llm_client.py             # Тестовый клиент YandexGPT
├── main.py                   # Точка входа приложения
├── pyproject.toml            # Конфигурация проекта
├── README.md
├── setup_knowledge_base.py   # Наполнение базы знаний
├── site_content.txt          # Исходные тексты с сайта
├── uv.lock
├── lancedb_data/             # Локальная векторная БД (не в Git)
└── tests/
    └── test_main.py          # Автоматические тесты (pytest)
```

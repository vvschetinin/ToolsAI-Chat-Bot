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

## Итоговая структура проекта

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

# Инструкция по развёртыванию на VPS HandyHost

## Целевая среда

- Хостинг: HandyHost, тариф RU-KVM-2
- ОС: Ubuntu 24.04
- Ресурсы: 2 Core, 2 ГБ RAM, 40 ГБ NVMe
- Домен: vschetinin.ru

## Предварительные требования

- Арендованный VPS с Ubuntu 24.04
- SSH-доступ (логин root или sudo-пользователь)
- Домен vschetinin.ru, указывающий на IP сервера

## Шаги развёртывания

1. Подключение к серверу по SSH
2. Установка системных зависимостей (Python 3.14, uv, git)
3. Клонирование/загрузка проекта на сервер
4. Настройка переменных окружения (.env)
5. Наполнение базы знаний (setup_knowledge_base.py)
6. Настройка systemd для автозапуска FastAPI
7. Настройка Nginx как обратного прокси
8. Получение HTTPS-сертификата (Let's Encrypt)
9. Подключение виджета к реальному сайту

## Команды быстрого старта (после настройки)

```bash
# Запуск сервера в режиме разработки
uv run uvicorn app:app --reload --host 127.0.0.1 --port 8000

# Запуск в продакшене (через systemd)
sudo systemctl start chatbot
sudo systemctl status chatbot

# Просмотр логов
sudo journalctl -u chatbot -f
```

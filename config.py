"""Модуль для безопасной загрузки переменных окружения из файла .env"""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Конфигурация приложения."""

    # Field(...) говорит Pylance: "Значение будет взято из .env,
    # поэтому не ругайся на отсутствие аргументов"
    yandex_api_key: str = Field(..., description="Статический API-ключ YandexGPT")
    folder_id: str = Field(..., description="Идентификатор каталога Yandex Cloud")

    # Указываем, что настройки нужно брать из файла .env
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# Создаём единственный экземпляр настроек для всего проекта
settings = Settings()  # type: ignore[call-arg]

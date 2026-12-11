import pytest
import requests

from config import BASE_URL


# Общая фикстура для API-запросов
@pytest.fixture
def api_session():

    # Создаём HTTP-сессию
    session = requests.Session()

    # Устанавливаем базовый адрес API
    session.base_url = BASE_URL

    # Устанавливаем общий заголовок
    session.headers.update({
        "Content-Type": "application/json"
    })

    # Ограничиваем время ожидания ответа
    session.timeout = 10

    # Передаём сессию тестам
    yield session

    # Закрываем сессию после теста
    session.close()
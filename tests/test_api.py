import pytest
import allure

from test_data import POST_DATA


# GET — получение существующей записи
@allure.title("Получение существующей записи")
@allure.description("Проверка получения записи по ID через GET-запрос")
@allure.feature("API Posts")
@allure.story("Получение записи")
def test_get_post(api_session):

    with allure.step("Подготовка URL запроса"):
        url = f"{api_session.base_url}/posts/1"

    with allure.step("Отправка GET-запроса"):
        response = api_session.get(url, timeout=10)

    with allure.step("Проверка HTTP-статуса 200"):
        assert response.status_code == 200

    with allure.step("Получение JSON-ответа"):
        data = response.json()

        allure.attach(
            response.text,
            name="Ответ API",
            attachment_type=allure.attachment_type.JSON
        )

    with allure.step("Проверка данных записи"):
        assert data["userId"] == 1
        assert data["id"] == 1
        assert data["title"] != ""
        assert data["body"] != ""

# GET — запрос несуществующей записи
@allure.title("Проверка запроса несуществующей записи")
@allure.description("Проверка, что API возвращает HTTP 404 для отсутствующего ID")
@allure.feature("API Posts")
@allure.story("Обработка несуществующей записи")
def test_get_not_found(api_session):

    with allure.step("Подготовка URL несуществующей записи"):
        url = f"{api_session.base_url}/posts/999999"

    with allure.step("Отправка GET-запроса"):
        response = api_session.get(url, timeout=10)

    with allure.step("Проверка HTTP-статуса 404"):
        assert response.status_code == 404

    with allure.step("Проверка тела ответа"):
        allure.attach(
            response.text,
            name="Ответ API",
            attachment_type=allure.attachment_type.TEXT
        )


# POST — создание записи
@allure.title("Создание новой записи")
@allure.description("Проверка создания записи через POST-запрос и получения данных в ответе")
@allure.feature("API Posts")
@allure.story("Создание записи")
def test_create_post(api_session):

    with allure.step("Подготовка данных новой записи"):
        url = f"{api_session.base_url}/posts"

    with allure.step("Отправка POST-запроса"):
        response = api_session.post(
            url,
            json=POST_DATA,
            timeout=10
        )

    with allure.step("Проверка HTTP-статуса 201"):
        assert response.status_code == 201

    with allure.step("Получение JSON-ответа"):
        data = response.json()

    with allure.step("Прикрепление ответа API к отчету"):
        allure.attach(
            response.text,
            name="Ответ API",
            attachment_type=allure.attachment_type.JSON
        )

    with allure.step("Проверка созданной записи"):
        assert data["title"] == POST_DATA["title"]
        assert data["body"] == POST_DATA["body"]
        assert data["userId"] == POST_DATA["userId"]
        assert "id" in data


# PUT — обновление записи
@allure.title("Обновление существующей записи")
@allure.description("Проверка обновления записи через PUT-запрос")
@allure.feature("API Posts")
@allure.story("Обновление записи")
def test_update_post(api_session):

    with allure.step("Подготовка данных для обновления"):
        url = f"{api_session.base_url}/posts/1"

        payload = {
            "id": 1,
            "title": "Updated QA Test",
            "body": "Learning API Automation with Pytest",
            "userId": 1
        }

    with allure.step("Отправка PUT-запроса"):
        response = api_session.put(
            url,
            json=payload,
            timeout=10
        )

    with allure.step("Проверка HTTP-статуса 200"):
        assert response.status_code == 200

    with allure.step("Получение JSON-ответа"):
        data = response.json()

    with allure.step("Прикрепление ответа API к отчету"):
        allure.attach(
            response.text,
            name="Ответ API",
            attachment_type=allure.attachment_type.JSON
        )

    with allure.step("Проверка обновлённых данных"):
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["id"] == 1

# DELETE — удаление записи
@allure.title("Удаление существующей записи")
@allure.description("Проверка удаления записи через DELETE-запрос")
@allure.feature("API Posts")
@allure.story("Удаление записи")
def test_delete_post(api_session):

    with allure.step("Подготовка URL записи"):
        url = f"{api_session.base_url}/posts/1"

    with allure.step("Отправка DELETE-запроса"):
        response = api_session.delete(url, timeout=10)

    with allure.step("Проверка HTTP-статуса 200"):
        assert response.status_code == 200

    with allure.step("Проверка пустого ответа"):
        assert response.json() == {}

    with allure.step("Прикрепление ответа API к отчету"):
        allure.attach(
            response.text,
            name="Ответ API",
            attachment_type=allure.attachment_type.TEXT
        )
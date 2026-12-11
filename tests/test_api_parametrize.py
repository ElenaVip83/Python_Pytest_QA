import pytest
import allure


@pytest.mark.parametrize(
    "title, body, user_id",
    [
        ("ONAY Test 1", "Payment test", 1),
        ("ONAY Test 2", "Ticket test", 2),
        ("ONAY Test 3", "Route test", 3),
    ]
)
@allure.title("Создание записи: {title}")
@allure.description("Проверка создания записи POST-запросом с разными тестовыми данными")
@allure.feature("API Posts")
@allure.story("Параметризованное создание записи")
def test_create_post_parametrize(api_session, title, body, user_id):

    with allure.step("Подготовка URL запроса"):
        url = f"{api_session.base_url}/posts"

    with allure.step("Подготовка тестовых данных"):
        payload = {
            "title": title,
            "body": body,
            "userId": user_id
        }

    with allure.step("Отправка POST-запроса"):
        response = api_session.post(url, json=payload, timeout=10)

    with allure.step("Проверка HTTP-статуса 201"):
        assert response.status_code == 201

    with allure.step("Получение JSON-ответа"):
        data = response.json()

    with allure.step("Проверка данных созданной записи"):
        assert data["title"] == title
        assert data["body"] == body
        assert data["userId"] == user_id
        assert "id" in data
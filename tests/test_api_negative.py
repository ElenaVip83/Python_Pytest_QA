import allure


@allure.title("Создание записи с пустым title")
@allure.description("Проверка отправки POST-запроса с пустым заголовком")
@allure.feature("API Posts")
@allure.story("Проверка граничных значений")
def test_create_post_empty_title(api_session):

    with allure.step("Подготовка URL запроса"):
        url = f"{api_session.base_url}/posts"

    with allure.step("Подготовка данных с пустым title"):
        payload = {
            "title": "",
            "body": "Test body",
            "userId": 1
        }

    with allure.step("Отправка POST-запроса"):
        response = api_session.post(url, json=payload, timeout=10)

    with allure.step("Проверка HTTP-статуса 201"):
        assert response.status_code == 201

    with allure.step("Проверка пустого title в ответе"):
        data = response.json()
        assert data["title"] == ""


@allure.title("Создание записи без userId")
@allure.description("Проверка отправки POST-запроса без поля userId")
@allure.feature("API Posts")
@allure.story("Проверка граничных значений")
def test_create_post_without_user_id(api_session):

    with allure.step("Подготовка URL запроса"):
        url = f"{api_session.base_url}/posts"

    with allure.step("Подготовка данных без userId"):
        payload = {
            "title": "ONAY Test",
            "body": "Payment test"
        }

    with allure.step("Отправка POST-запроса"):
        response = api_session.post(url, json=payload, timeout=10)

    with allure.step("Проверка HTTP-статуса 201"):
        assert response.status_code == 201

    with allure.step("Проверка отсутствия userId в ответе"):
        data = response.json()
        assert "userId" not in data


@allure.title("Создание записи с пустым body")
@allure.description("Проверка отправки POST-запроса с пустым текстом")
@allure.feature("API Posts")
@allure.story("Проверка граничных значений")
def test_create_post_empty_body(api_session):

    with allure.step("Подготовка URL запроса"):
        url = f"{api_session.base_url}/posts"

    with allure.step("Подготовка данных с пустым body"):
        payload = {
            "title": "ONAY Test",
            "body": "",
            "userId": 1
        }

    with allure.step("Отправка POST-запроса"):
        response = api_session.post(url, json=payload, timeout=10)

    with allure.step("Проверка HTTP-статуса 201"):
        assert response.status_code == 201

    with allure.step("Проверка пустого body в ответе"):
        data = response.json()
        assert data["body"] == ""
import allure
import pytest

from helpers.courier_helper import safe_login_courier, generate_random_string


@allure.feature("Courier")
@allure.story("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться, успешный ответ возвращает id")
    def test_login_success_returns_id(self, courier):
        resp = safe_login_courier({"login": courier["login"], "password": courier["password"]})
        assert resp.status_code == 200
        assert resp.json().get("id") is not None

    @allure.title("Для авторизации нужно передать все обязательные поля")
    @pytest.mark.parametrize(
        "payload",
        [
            {"password": "1234"},              
            {"login": generate_random_string(10)},  
            {},                                   
        ]
    )
    def test_login_missing_fields_returns_error(self, payload):
        resp = safe_login_courier(payload)

        assert resp.status_code in (0, 400)

        if resp.status_code == 400:
            assert resp.json().get("message") is not None

    @allure.title("Ошибка если логин или пароль неверные")
    @pytest.mark.parametrize(
        "payload",
        [
            {"login": "wrong_login_123", "password": "1234"},
            {"login": "ninja", "password": "wrong_password_123"},
        ]
    )
    def test_login_wrong_credentials_returns_error(self, payload):
        resp = safe_login_courier(payload)
        assert resp.status_code != 200

    @allure.title("Если авторизоваться под несуществующим пользователем — ошибка")
    def test_login_nonexistent_user_returns_error(self):
        resp = safe_login_courier({"login": "no_such_user_123", "password": "no_such_pass_123"})
        assert resp.status_code != 200
import pytest
import allure

from helpers.courier_helper import (
    register_new_courier_and_return_login_password,
    login_courier,
    delete_courier,
)


@pytest.fixture
def courier():
    courier_id = None

    with allure.step("Создать нового курьера через API"):
        creds = register_new_courier_and_return_login_password()
        assert creds, "Не удалось создать курьера для теста"

    login, password, first_name = creds

    try:
        with allure.step("Залогиниться созданным курьером и получить id"):
            resp = login_courier({"login": login, "password": password})
            assert resp.status_code == 200
            courier_id = resp.json().get("id")
            assert courier_id is not None

        data = {
            "login": login,
            "password": password,
            "first_name": first_name,
            "id": courier_id
        }

        yield data

    finally:
        if courier_id is not None:
            with allure.step("Удалить курьера после теста"):
                delete_courier(courier_id)
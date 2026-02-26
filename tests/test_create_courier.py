import allure
import pytest

from helpers.courier_helper import create_courier, login_courier, delete_courier
from helpers.generators import generate_random_string


@allure.feature("Courier")
@allure.story("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }

        resp = create_courier(payload)

        assert resp.status_code == 201
        assert resp.json() == {"ok": True}

        login_resp = login_courier({"login": payload["login"], "password": payload["password"]})
        courier_id = login_resp.json().get("id")
        delete_courier(courier_id)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_cannot_create_duplicate_courier(self):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }

        resp1 = create_courier(payload)
        assert resp1.status_code == 201
        assert resp1.json() == {"ok": True}

        resp2 = create_courier(payload)
        assert resp2.status_code == 409
        assert "message" in resp2.json()

        login_resp = login_courier({"login": payload["login"], "password": payload["password"]})
        courier_id = login_resp.json().get("id")
        delete_courier(courier_id)

    @allure.title("Чтобы создать курьера, нужно передать login и password")
    @pytest.mark.parametrize(
        "payload",
        [
            {"password": "1234", "firstName": "saske"},
            {"login": generate_random_string(10), "firstName": "saske"},
            {},
        ]
    )
    def test_create_courier_missing_required_fields_returns_error(self, payload):
        resp = create_courier(payload)
        assert resp.status_code == 400
        assert resp.json().get("message") is not None

    @allure.title("Курьера можно создать без firstName (firstName не обязателен)")
    def test_create_courier_without_firstname_success(self):
        payload = {
            "login": generate_random_string(10),
            "password": generate_random_string(10),
        }

        resp = create_courier(payload)
        assert resp.status_code == 201
        assert resp.json() == {"ok": True}

        login_resp = login_courier({"login": payload["login"], "password": payload["password"]})
        courier_id = login_resp.json().get("id")
        delete_courier(courier_id)
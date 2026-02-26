import allure
import pytest
import requests

from config.settings import BASE_URL, TIMEOUT
from data.order_payloads import base_order_payload


@allure.feature("Orders")
@allure.story("Создание заказа")
class TestCreateOrder:

    @allure.title("Можно создать заказ с разными вариантами цвета")
    @pytest.mark.parametrize(
        "colors",
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            None,
        ]
    )
    def test_create_order_color_variants_returns_track(self, colors):
        payload = base_order_payload()

        if colors is not None:
            payload["color"] = colors

        resp = requests.post(f"{BASE_URL}/api/v1/orders", json=payload, timeout=TIMEOUT)

        assert resp.status_code == 201
        body = resp.json()
        assert "track" in body
        assert body["track"] is not None
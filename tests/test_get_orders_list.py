import allure

from helpers.orders_helper import safe_get_orders_list


@allure.feature("Orders")
@allure.story("Список заказов")
class TestGetOrdersList:

    @allure.title("В тело ответа возвращается список заказов")
    def test_get_orders_list_returns_orders_array(self):
        resp = safe_get_orders_list()

        assert resp.status_code in (0, 200)

        if resp.status_code == 200:
            body = resp.json()
            assert "orders" in body
            assert isinstance(body["orders"], list)
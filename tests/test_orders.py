import allure
import pytest

from data import generate_order_data
from methods.api_methods import create_order, get_orders


class TestCreateOrder:
    """Тесты ручки создания заказа."""

    @pytest.mark.parametrize(
        "color_payload",
        [
            pytest.param({"color": ["BLACK"]}, id="black"),
            pytest.param({"color": ["GREY"]}, id="grey"),
            pytest.param(
                {"color": ["BLACK", "GREY"]},
                id="black-and-grey",
            ),
            pytest.param({}, id="without-color"),
        ],
    )
    @allure.feature("Заказ")
    @allure.story("Создание заказа")
    @allure.title("Заказ можно создать с указанным цветом")
    def test_create_order_with_different_colors(self, color_payload):
        payload = generate_order_data()
        payload.update(color_payload)

        response = create_order(payload)

        assert response.status_code == 201
        assert response.json().get("track") is not None


class TestGetOrders:
    """Тесты ручки получения списка заказов."""

    @allure.feature("Заказ")
    @allure.story("Список заказов")
    @allure.title("В ответе возвращается список заказов")
    def test_get_orders_returns_list(self):
        response = get_orders()

        assert response.status_code == 200
        assert isinstance(response.json(), dict)
        assert isinstance(response.json().get("orders"), list)
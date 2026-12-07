import allure

from data import (
    ERROR_ACCEPT_COURIER_NOT_FOUND,
    ERROR_ACCEPT_MISSING_DATA,
    ERROR_ACCEPT_ORDER_NOT_FOUND,
    NON_EXISTENT_ID,
)
from methods.api_methods import (
    accept_order,
    accept_order_without_courier_id,
    accept_order_without_order_id,
)


class TestAcceptOrder:
    """Тесты ручки принятия заказа."""

    @allure.feature("Заказ")
    @allure.story("Принятие заказа")
    @allure.title("Курьер может принять заказ")
    def test_accept_order_success(self, courier, order):
        assert courier["create_response"].status_code == 201
        assert courier["login_response"].status_code == 200
        assert order["create_response"].status_code == 201
        assert order["track_response"].status_code == 200

        response = accept_order(
            order_id=order["id"],
            courier_id=courier["login_response"].json()["id"],
        )

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.feature("Заказ")
    @allure.story("Принятие заказа")
    @allure.title("Для принятия заказа требуется ID курьера")
    def test_accept_order_without_courier_id(self, order):
        assert order["create_response"].status_code == 201
        assert order["track_response"].status_code == 200

        response = accept_order_without_courier_id(order["id"])

        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": ERROR_ACCEPT_MISSING_DATA,
        }

    @allure.feature("Заказ")
    @allure.story("Принятие заказа")
    @allure.title("Нельзя принять заказ с несуществующим ID курьера")
    def test_accept_order_with_nonexistent_courier_id(self, order):
        assert order["create_response"].status_code == 201
        assert order["track_response"].status_code == 200

        response = accept_order(
            order_id=order["id"],
            courier_id=NON_EXISTENT_ID,
        )

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": ERROR_ACCEPT_COURIER_NOT_FOUND,
        }

    @allure.feature("Заказ")
    @allure.story("Принятие заказа")
    @allure.title("Запрос без ID заказа возвращает ошибку")
    def test_accept_order_without_order_id(self, courier):
        assert courier["create_response"].status_code == 201
        assert courier["login_response"].status_code == 200

        response = accept_order_without_order_id(
            courier["login_response"].json()["id"]
        )

        assert response.status_code == 404
        assert response.text.strip()

    @allure.feature("Заказ")
    @allure.story("Принятие заказа")
    @allure.title("Нельзя принять несуществующий заказ")
    def test_accept_nonexistent_order(self, courier):
        assert courier["create_response"].status_code == 201
        assert courier["login_response"].status_code == 200

        response = accept_order(
            order_id=NON_EXISTENT_ID,
            courier_id=courier["login_response"].json()["id"],
        )

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": ERROR_ACCEPT_ORDER_NOT_FOUND,
        }
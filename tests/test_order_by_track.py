import allure

from data import (
    ERROR_ORDER_TRACK_MISSING,
    ERROR_ORDER_TRACK_NOT_FOUND,
    NON_EXISTENT_TRACK,
)
from methods.api_methods import (
    get_order_by_track,
    get_order_without_track,
)


class TestGetOrderByTrack:
    """Тесты ручки получения заказа по номеру track."""

    @allure.feature("Заказ")
    @allure.story("Получение заказа по номеру")
    @allure.title("Заказ можно получить по track")
    def test_get_order_by_track_success(self, order):
        assert order["create_response"].status_code == 201
        assert order["track_response"].status_code == 200

        response = get_order_by_track(order["track"])

        assert response.status_code == 200
        assert response.json().get("order", {}).get("id") == order["id"]

    @allure.feature("Заказ")
    @allure.story("Получение заказа по номеру")
    @allure.title("Запрос без track возвращает ошибку")
    def test_get_order_without_track(self):
        response = get_order_without_track()

        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": ERROR_ORDER_TRACK_MISSING,
        }

    @allure.feature("Заказ")
    @allure.story("Получение заказа по номеру")
    @allure.title("Несуществующий track возвращает ошибку")
    def test_get_order_with_nonexistent_track(self):
        response = get_order_by_track(NON_EXISTENT_TRACK)

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": ERROR_ORDER_TRACK_NOT_FOUND,
        }
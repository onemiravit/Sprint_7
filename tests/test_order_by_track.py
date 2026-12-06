import allure

from data import NON_EXISTENT_TRACK
from methods.api_methods import get_order_by_track


@allure.feature("Заказ")
@allure.story("Получение заказа по номеру")
@allure.title("Заказ можно получить по track")
def test_get_order_by_track(order):
    response = get_order_by_track(order["track"])

    assert response.status_code == 200
    assert isinstance(response.json().get("order"), dict)


@allure.feature("Заказ")
@allure.story("Получение заказа по номеру")
@allure.title("Запрос без номера заказа возвращает ошибку")
def test_get_order_without_track_returns_error():
    response = get_order_by_track()

    assert response.status_code == 400
    assert response.json().get("message")


@allure.feature("Заказ")
@allure.story("Получение заказа по номеру")
@allure.title("Несуществующий номер заказа возвращает ошибку")
def test_get_order_with_nonexistent_track_returns_error():
    response = get_order_by_track(NON_EXISTENT_TRACK)

    assert response.status_code == 404
    assert response.json().get("message")
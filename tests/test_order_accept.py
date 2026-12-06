import allure

from data import NON_EXISTENT_ID
from methods.api_methods import accept_order


@allure.feature("Заказ")
@allure.story("Принятие заказа")
@allure.title("Курьер может принять заказ")
def test_accept_order(courier, order):
    response = accept_order(
        order_id=order["id"],
        courier_id=courier["id"],
    )

    assert response.status_code == 200
    assert response.json() == {"ok": True}


@allure.feature("Заказ")
@allure.story("Принятие заказа")
@allure.title("Для принятия заказа требуется ID курьера")
def test_accept_order_without_courier_id(order):
    response = accept_order(order_id=order["id"])

    assert response.status_code == 400
    assert response.json().get("message")


@allure.feature("Заказ")
@allure.story("Принятие заказа")
@allure.title("Нельзя принять заказ с несуществующим ID курьера")
def test_accept_order_with_nonexistent_courier_id(order):
    response = accept_order(
        order_id=order["id"],
        courier_id=NON_EXISTENT_ID,
    )

    assert response.status_code == 404
    assert response.json().get("message")


@allure.feature("Заказ")
@allure.story("Принятие заказа")
@allure.title("Запрос на принятие без ID заказа возвращает ошибку")
def test_accept_order_without_order_id(courier):
    response = accept_order(courier_id=courier["id"])

    # Без ID заказа запрос не должен завершаться успешным ответом.
    assert 400 <= response.status_code < 500


@allure.feature("Заказ")
@allure.story("Принятие заказа")
@allure.title("Нельзя принять заказ с несуществующим ID")
def test_accept_nonexistent_order(courier):
    response = accept_order(
        order_id=NON_EXISTENT_ID,
        courier_id=courier["id"],
    )

    assert response.status_code == 404
    assert response.json().get("message")
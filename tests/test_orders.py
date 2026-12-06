import allure
import pytest

from data import generate_order_data
from methods.api_methods import create_order, get_orders


@pytest.mark.parametrize(
    "color",
    [
        pytest.param(["BLACK"], id="black"),
        pytest.param(["GREY"], id="grey"),
        pytest.param(["BLACK", "GREY"], id="black-and-grey"),
        pytest.param(None, id="without-color"),
    ],
)
@allure.feature("Заказ")
@allure.story("Создание заказа")
@allure.title("Заказ можно создать с цветом {color}")
def test_create_order_with_different_colors(color):
    payload = generate_order_data()

    # Если color равен None, поле не добавляется в тело запроса.
    if color is not None:
        payload["color"] = color

    response = create_order(payload)

    assert response.status_code == 201
    assert response.json().get("track") is not None


@allure.feature("Заказ")
@allure.story("Список заказов")
@allure.title("В ответе на запрос списка возвращается массив заказов")
def test_get_orders_returns_list():
    response = get_orders()

    assert response.status_code == 200

    body = response.json()
    assert isinstance(body, dict)
    assert isinstance(body.get("orders"), list)
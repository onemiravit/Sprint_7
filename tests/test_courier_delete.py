import allure

from data import NON_EXISTENT_ID
from methods.api_methods import delete_courier


@allure.feature("Курьер")
@allure.story("Удаление курьера")
@allure.title("Курьера можно удалить")
def test_delete_courier(courier):
    response = delete_courier(courier["id"])

    assert response.status_code == 200
    assert response.json() == {"ok": True}


@allure.feature("Курьер")
@allure.story("Удаление курьера")
@allure.title("Запрос на удаление без ID возвращает ошибку")
def test_delete_courier_without_id_returns_error():
    # Запрос отправляется без ID, как указано в пути ручки.
    response = delete_courier()

    assert 400 <= response.status_code < 500


@allure.feature("Курьер")
@allure.story("Удаление курьера")
@allure.title("Удаление курьера с несуществующим ID возвращает ошибку")
def test_delete_courier_with_nonexistent_id_returns_error():
    response = delete_courier(NON_EXISTENT_ID)

    assert response.status_code == 404
    assert response.json().get("message")
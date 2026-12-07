import allure

from data import ERROR_DELETE_COURIER_NOT_FOUND, NON_EXISTENT_ID
from methods.api_methods import (
    delete_courier,
    delete_courier_without_id,
)


class TestDeleteCourier:
    """Тесты ручки удаления курьера."""

    @allure.feature("Курьер")
    @allure.story("Удаление курьера")
    @allure.title("Курьера можно удалить")
    def test_delete_courier_success(self, courier):
        assert courier["create_response"].status_code == 201
        assert courier["login_response"].status_code == 200

        courier_id = courier["login_response"].json()["id"]
        response = delete_courier(courier_id)

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.feature("Курьер")
    @allure.story("Удаление курьера")
    @allure.title("Запрос на удаление без ID возвращает ошибку")
    def test_delete_courier_without_id(self):
        response = delete_courier_without_id()

        assert response.status_code == 404
        assert response.text.strip()

    @allure.feature("Курьер")
    @allure.story("Удаление курьера")
    @allure.title("Несуществующий ID курьера возвращает ошибку")
    def test_delete_courier_with_nonexistent_id(self):
        response = delete_courier(NON_EXISTENT_ID)

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": ERROR_DELETE_COURIER_NOT_FOUND,
        }
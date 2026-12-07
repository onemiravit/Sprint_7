import allure
import pytest

from data import (
    ERROR_COURIER_LOGIN_REQUIRED,
    ERROR_COURIER_NOT_FOUND,
    generate_courier_data,
)
from methods.api_methods import login_courier


class TestCourierLogin:
    """Тесты ручки авторизации курьера."""

    @allure.feature("Курьер")
    @allure.story("Авторизация")
    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, courier):
        assert courier["create_response"].status_code == 201
        assert courier["login_response"].status_code == 200
        assert courier["login_response"].json().get("id") is not None

        response = login_courier(
            {
                "login": courier["data"]["login"],
                "password": courier["data"]["password"],
            }
        )

        assert response.status_code == 200
        assert response.json().get("id") == courier["login_response"].json()["id"]

    @pytest.mark.parametrize(
        "missing_field",
        ["login", "password"],
        ids=["without-login", "without-password"],
    )
    @allure.feature("Курьер")
    @allure.story("Авторизация")
    @allure.title("Авторизация без поля {missing_field} возвращает ошибку")
    def test_login_without_required_field(self, courier_data, missing_field):
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"],
        }
        payload.pop(missing_field)

        response = login_courier(payload)

        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": ERROR_COURIER_LOGIN_REQUIRED,
        }

    @pytest.mark.parametrize(
        "wrong_field",
        ["login", "password"],
        ids=["wrong-login", "wrong-password"],
    )
    @allure.feature("Курьер")
    @allure.story("Авторизация")
    @allure.title("Авторизация с неверным полем {wrong_field} возвращает ошибку")
    def test_login_with_wrong_credentials(self, courier, wrong_field):
        assert courier["create_response"].status_code == 201
        assert courier["login_response"].status_code == 200

        payload = {
            "login": courier["data"]["login"],
            "password": courier["data"]["password"],
        }
        payload[wrong_field] = f"wrong-{payload[wrong_field]}"

        response = login_courier(payload)

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": ERROR_COURIER_NOT_FOUND,
        }

    @allure.feature("Курьер")
    @allure.story("Авторизация")
    @allure.title("Несуществующий курьер не может авторизоваться")
    def test_login_with_nonexistent_user(self):
        unknown_courier = generate_courier_data()

        response = login_courier(
            {
                "login": unknown_courier["login"],
                "password": unknown_courier["password"],
            }
        )

        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": ERROR_COURIER_NOT_FOUND,
        }
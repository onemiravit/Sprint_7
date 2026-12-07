import allure
import pytest

from data import (
    ERROR_COURIER_CREATE_REQUIRED,
    ERROR_COURIER_DUPLICATE_LOGIN,
    generate_courier_data,
)
from methods.api_methods import create_courier


class TestCreateCourier:
    """Тесты ручки создания курьера."""

    @allure.feature("Курьер")
    @allure.story("Создание курьера")
    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, courier_factory, courier_data):
        response = courier_factory(courier_data)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.feature("Курьер")
    @allure.story("Создание курьера")
    @allure.title("Нельзя создать одного курьера дважды")
    def test_cannot_create_the_same_courier_twice(
        self,
        courier_factory,
        courier_data,
    ):
        first_response = courier_factory(courier_data)

        assert first_response.status_code == 201
        assert first_response.json() == {"ok": True}

        second_response = create_courier(courier_data)

        assert second_response.status_code == 409
        assert second_response.json() == {
            "code": 409,
            "message": ERROR_COURIER_DUPLICATE_LOGIN,
        }

    @allure.feature("Курьер")
    @allure.story("Создание курьера")
    @allure.title("Нельзя создать курьера с занятым логином")
    def test_cannot_create_courier_with_existing_login(
        self,
        courier_factory,
        courier_data,
    ):
        first_response = courier_factory(courier_data)

        assert first_response.status_code == 201
        assert first_response.json() == {"ok": True}

        another_courier = generate_courier_data()
        another_courier["login"] = courier_data["login"]

        response = create_courier(another_courier)

        assert response.status_code == 409
        assert response.json() == {
            "code": 409,
            "message": ERROR_COURIER_DUPLICATE_LOGIN,
        }

    @pytest.mark.parametrize(
        "missing_field",
        ["login", "password"],
        ids=["without-login", "without-password"],
    )
    @allure.feature("Курьер")
    @allure.story("Создание курьера")
    @allure.title("Без обязательного поля {missing_field} курьер не создаётся")
    def test_create_courier_without_required_field(
        self,
        courier_data,
        missing_field,
    ):
        payload = courier_data.copy()
        payload.pop(missing_field)

        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": ERROR_COURIER_CREATE_REQUIRED,
        }

    @allure.feature("Курьер")
    @allure.story("Создание курьера")
    @allure.title("Для создания курьера не обязательно передавать имя")
    def test_create_courier_without_first_name(
        self,
        courier_factory,
        courier_data,
    ):
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"],
        }

        response = courier_factory(payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}
import allure
import pytest

from data import generate_courier_data
from methods.api_methods import create_courier


@allure.feature("Курьер")
@allure.story("Создание курьера")
@allure.title("Курьера можно создать")
def test_create_courier(courier_factory, courier_data):
    # Фабрика запоминает созданного курьера для последующей очистки.
    response = courier_factory(courier_data)

    assert response.status_code == 201
    assert response.json() == {"ok": True}


@allure.feature("Курьер")
@allure.story("Создание курьера")
@allure.title("Нельзя создать одного и того же курьера дважды")
def test_cannot_create_the_same_courier_twice(courier_factory, courier_data):
    first_response = courier_factory(courier_data)
    assert first_response.status_code == 201

    # Повторно отправляем те же данные напрямую, чтобы не регистрировать
    # неуспешную попытку в фикстуре очистки.
    second_response = create_courier(courier_data)

    assert second_response.status_code == 409
    assert second_response.json().get("message")


@allure.feature("Курьер")
@allure.story("Создание курьера")
@allure.title("Нельзя создать курьера с уже занятым логином")
def test_cannot_create_courier_with_existing_login(
    courier_factory,
    courier_data,
):
    first_response = courier_factory(courier_data)
    assert first_response.status_code == 201

    another_courier = generate_courier_data()
    another_courier["login"] = courier_data["login"]

    response = create_courier(another_courier)

    assert response.status_code == 409
    assert response.json().get("message")


@pytest.mark.parametrize(
    "missing_field",
    ["login", "password"],
    ids=["without-login", "without-password"],
)
@allure.feature("Курьер")
@allure.story("Создание курьера")
@allure.title("Без обязательного поля {missing_field} курьер не создаётся")
def test_create_courier_without_required_field(courier_data, missing_field):
    payload = courier_data.copy()
    payload.pop(missing_field)

    response = create_courier(payload)

    assert response.status_code == 400
    assert response.json().get("message")


@allure.feature("Курьер")
@allure.story("Создание курьера")
@allure.title("Имя курьера не является обязательным полем")
def test_create_courier_without_first_name(courier_factory, courier_data):
    # Для создания достаточно передать логин и пароль.
    payload = {
        "login": courier_data["login"],
        "password": courier_data["password"],
    }

    response = courier_factory(payload)

    assert response.status_code == 201
    assert response.json() == {"ok": True}
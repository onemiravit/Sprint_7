import allure
import pytest

from data import generate_courier_data, generate_random_string
from methods.api_methods import login_courier


@allure.feature("Курьер")
@allure.story("Авторизация")
@allure.title("Курьер может авторизоваться")
def test_courier_can_login(courier):
    response = login_courier(
        {
            "login": courier["login"],
            "password": courier["password"],
        }
    )

    assert response.status_code == 200
    assert response.json().get("id") == courier["id"]


@pytest.mark.parametrize(
    "missing_field",
    ["login", "password"],
    ids=["without-login", "without-password"],
)
@allure.feature("Курьер")
@allure.story("Авторизация")
@allure.title("Авторизация без поля {missing_field} возвращает ошибку")
def test_login_without_required_field(courier, missing_field):
    payload = {
        "login": courier["login"],
        "password": courier["password"],
    }
    payload.pop(missing_field)

    response = login_courier(payload)

    assert response.status_code == 400
    assert response.json().get("message")


@pytest.mark.parametrize(
    "wrong_field",
    ["login", "password"],
    ids=["wrong-login", "wrong-password"],
)
@allure.feature("Курьер")
@allure.story("Авторизация")
@allure.title("Авторизация с неверным полем {wrong_field} возвращает ошибку")
def test_login_with_wrong_credentials(courier, wrong_field):
    payload = {
        "login": courier["login"],
        "password": courier["password"],
    }

    # По очереди подменяем логин или пароль на случайное значение.
    payload[wrong_field] = generate_random_string()
    response = login_courier(payload)

    assert response.status_code == 404
    assert response.json().get("message")


@allure.feature("Курьер")
@allure.story("Авторизация")
@allure.title("Несуществующий курьер не может авторизоваться")
def test_login_with_nonexistent_user():
    unknown_courier = generate_courier_data()

    response = login_courier(
        {
            "login": unknown_courier["login"],
            "password": unknown_courier["password"],
        }
    )

    assert response.status_code == 404
    assert response.json().get("message")
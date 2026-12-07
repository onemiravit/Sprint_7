import pytest

from data import generate_courier_data, generate_order_data
from methods.api_methods import (
    create_courier,
    create_order,
    delete_courier,
    get_order_by_track,
    login_courier,
)


@pytest.fixture
def courier_data():
    """Возвращает данные нового курьера."""
    return generate_courier_data()


@pytest.fixture
def courier_factory():
    """Создаёт курьеров и удаляет успешно зарегистрированных после теста."""
    registered_couriers = []

    def _create_courier(payload):
        response = create_courier(payload)

        if response.status_code == 201:
            registered_couriers.append(
                {
                    "login": payload["login"],
                    "password": payload["password"],
                }
            )

        return response

    yield _create_courier

    for credentials in registered_couriers:
        login_response = login_courier(credentials)

        # Курьер мог быть удалён самим тестом.
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            delete_courier(courier_id)


@pytest.fixture
def courier(courier_factory, courier_data):
    """Создаёт курьера и возвращает ответы регистрации и авторизации."""
    create_response = courier_factory(courier_data)

    login_response = login_courier(
        {
            "login": courier_data["login"],
            "password": courier_data["password"],
        }
    )

    return {
        "data": courier_data,
        "create_response": create_response,
        "login_response": login_response,
    }


@pytest.fixture
def order():
    """Создаёт заказ и возвращает ответы создания и поиска по track."""
    create_response = create_order(generate_order_data())
    track = create_response.json().get("track")
    track_response = get_order_by_track(track)
    order_id = track_response.json().get("order", {}).get("id")

    # У API нет ручки удаления заказа.
    return {
        "create_response": create_response,
        "track": track,
        "track_response": track_response,
        "id": order_id,
    }
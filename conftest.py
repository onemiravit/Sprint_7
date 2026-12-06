import requests
import pytest

from data import generate_courier_data, generate_order_data
from methods.api_methods import (
    accept_order,
    create_courier,
    create_order,
    delete_courier,
    get_order_by_track,
    login_courier,
)


@pytest.fixture
def courier_data():
    """Возвращает данные нового курьера для теста."""
    return generate_courier_data()


@pytest.fixture
def courier_factory():
    """Регистрирует курьеров и удаляет их после завершения теста."""
    registered_couriers = []

    def _create_courier(payload):
        response = create_courier(payload)

        # Сохраняем данные только успешно зарегистрированных курьеров.
        if response.status_code == 201:
            registered_couriers.append(
                {
                    "login": payload["login"],
                    "password": payload["password"],
                }
            )

        return response

    yield _create_courier

    # После теста авторизуемся под каждым созданным курьером и удаляем его.
    for credentials in registered_couriers:
        try:
            login_response = login_courier(credentials)

            if login_response.status_code == 200:
                courier_id = login_response.json().get("id")

                if courier_id is not None:
                    delete_courier(courier_id)

        # Ошибка очистки не должна подменять результат теста.
        except (requests.RequestException, ValueError, AttributeError):
            pass


@pytest.fixture
def courier(courier_factory, courier_data):
    """Создаёт курьера и возвращает его данные вместе с ID."""
    create_response = courier_factory(courier_data)
    assert create_response.status_code == 201, create_response.text

    login_response = login_courier(
        {
            "login": courier_data["login"],
            "password": courier_data["password"],
        }
    )
    assert login_response.status_code == 200, login_response.text

    return {
        **courier_data,
        "id": login_response.json()["id"],
    }


@pytest.fixture
def order():
    """Создаёт заказ и получает его ID по возвращённому track."""
    create_response = create_order(generate_order_data())
    assert create_response.status_code == 201, create_response.text

    track = create_response.json().get("track")
    assert track is not None, create_response.text

    order_response = get_order_by_track(track)
    assert order_response.status_code == 200, order_response.text

    order_info = order_response.json().get("order")
    assert isinstance(order_info, dict), order_response.text
    assert order_info.get("id") is not None, order_response.text

    return {
        "track": track,
        "id": order_info["id"],
    }
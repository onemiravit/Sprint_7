import requests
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
    """Создаёт курьеров и удаляет их после завершения теста."""
    registered_couriers = []

    def _create_courier(payload):
        response = create_courier(payload)

        # Сохраняем данные только успешно созданных курьеров.
        if response.status_code == 201:
            registered_couriers.append(
                {
                    "login": payload["login"],
                    "password": payload["password"],
                }
            )

        return response

    yield _create_courier

    # Удаляем курьеров, созданных в тесте или в его фикстурах.
    for credentials in registered_couriers:
        try:
            login_response = login_courier(credentials)

            if login_response.status_code == 200:
                courier_id = login_response.json().get("id")

                if courier_id is not None:
                    delete_courier(courier_id)

        # Ошибка очистки не должна прерывать выполнение тестов.
        except (requests.RequestException, ValueError, AttributeError):
            pass


@pytest.fixture
def registered_courier(courier_factory, courier_data):
    """Создаёт курьера как предусловие для теста."""
    courier_factory(courier_data)
    return courier_data


@pytest.fixture
def courier(registered_courier):
    """Возвращает данные созданного курьера и его ID."""
    login_response = login_courier(
        {
            "login": registered_courier["login"],
            "password": registered_courier["password"],
        }
    )

    return {
        **registered_courier,
        "id": login_response.json().get("id"),
    }


@pytest.fixture
def order():
    """Создаёт заказ и получает его ID по номеру track."""
    create_response = create_order(generate_order_data())
    track = create_response.json().get("track")
    track_response = get_order_by_track(track)
    order_id = track_response.json().get("order", {}).get("id")

    # У API нет ручки удаления заказа.
    return {
        "track": track,
        "id": order_id,
    }
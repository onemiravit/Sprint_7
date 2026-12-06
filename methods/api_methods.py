import requests

from urls import (
    ACCEPT_ORDER_URL,
    COURIER_LOGIN_URL,
    CREATE_COURIER_URL,
    CREATE_ORDER_URL,
    DELETE_COURIER_URL,
    ORDER_LIST_URL,
    ORDER_TRACK_URL,
    REQUEST_TIMEOUT,
)


def create_courier(payload):
    """Отправляет запрос на создание курьера."""
    return requests.post(
        CREATE_COURIER_URL,
        json=payload,
        timeout=REQUEST_TIMEOUT,
    )


def login_courier(payload):
    """Отправляет запрос на авторизацию курьера."""
    return requests.post(
        COURIER_LOGIN_URL,
        json=payload,
        timeout=REQUEST_TIMEOUT,
    )


def delete_courier(courier_id=None):
    """Удаляет курьера; без ID отправляет запрос на базовый URL ручки."""
    url = DELETE_COURIER_URL

    if courier_id is not None:
        url = f"{DELETE_COURIER_URL}/{courier_id}"

    return requests.delete(url, timeout=REQUEST_TIMEOUT)


def create_order(payload):
    """Отправляет запрос на создание заказа."""
    return requests.post(
        CREATE_ORDER_URL,
        json=payload,
        timeout=REQUEST_TIMEOUT,
    )


def get_orders():
    """Получает список заказов."""
    return requests.get(
        ORDER_LIST_URL,
        timeout=REQUEST_TIMEOUT,
    )


def accept_order(order_id=None, courier_id=None):
    """Отправляет запрос на принятие заказа курьером."""
    url = ACCEPT_ORDER_URL
    params = {}

    # ID заказа указывается в пути, а ID курьера — в query-параметрах.
    if order_id is not None:
        url = f"{ACCEPT_ORDER_URL}/{order_id}"

    if courier_id is not None:
        params["courierId"] = courier_id

    return requests.put(
        url,
        params=params,
        timeout=REQUEST_TIMEOUT,
    )


def get_order_by_track(track=None):
    """Получает заказ по номеру track."""
    params = {}

    # Если track не передан, запрос отправляется без query-параметра.
    if track is not None:
        params["t"] = track

    return requests.get(
        ORDER_TRACK_URL,
        params=params,
        timeout=REQUEST_TIMEOUT,
    )
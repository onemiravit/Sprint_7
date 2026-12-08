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


def delete_courier(courier_id):
    """Отправляет запрос на удаление курьера по ID."""
    return requests.delete(
        f"{DELETE_COURIER_URL}/{courier_id}",
        timeout=REQUEST_TIMEOUT,
    )


def delete_courier_without_id():
    """Отправляет запрос на удаление курьера без ID."""
    return requests.delete(
        f"{DELETE_COURIER_URL}/",
        timeout=REQUEST_TIMEOUT,
    )


def create_order(payload):
    """Отправляет запрос на создание заказа."""
    return requests.post(
        CREATE_ORDER_URL,
        json=payload,
        timeout=REQUEST_TIMEOUT,
    )


def get_orders():
    """Отправляет запрос на получение списка заказов."""
    return requests.get(
        ORDER_LIST_URL,
        timeout=REQUEST_TIMEOUT,
    )


def accept_order(order_id, courier_id):
    """Отправляет запрос на принятие заказа курьером."""
    return requests.put(
        f"{ACCEPT_ORDER_URL}/{order_id}",
        params={"courierId": courier_id},
        timeout=REQUEST_TIMEOUT,
    )


def accept_order_without_courier_id(order_id):
    """Отправляет запрос на принятие заказа без ID курьера."""
    return requests.put(
        f"{ACCEPT_ORDER_URL}/{order_id}",
        timeout=REQUEST_TIMEOUT,
    )


def accept_order_without_order_id(courier_id):
    """Отправляет запрос на принятие заказа без ID заказа."""
    return requests.put(
        ACCEPT_ORDER_URL,
        params={"courierId": courier_id},
        timeout=REQUEST_TIMEOUT,
    )


def get_order_by_track(track):
    """Отправляет запрос на получение заказа по track."""
    return requests.get(
        ORDER_TRACK_URL,
        params={"t": track},
        timeout=REQUEST_TIMEOUT,
    )


def get_order_without_track():
    """Отправляет запрос на получение заказа без track."""
    return requests.get(
        ORDER_TRACK_URL,
        timeout=REQUEST_TIMEOUT,
    )
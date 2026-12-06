import random
import string
from datetime import date, timedelta


# Значения ID и track, которые должны соответствовать несуществующим ресурсам.
NON_EXISTENT_ID = 999_999_999
NON_EXISTENT_TRACK = "999999999"


def generate_random_string(length=10):
    """Генерирует случайную строку из строчных латинских букв."""
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def generate_courier_data():
    """Создаёт данные нового курьера с уникальными логином и паролем."""
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string(),
    }


def generate_order_data():
    """Создаёт валидное тело запроса для оформления заказа."""
    return {
        "firstName": "Test",
        "lastName": "Courier",
        "address": "Москва, улица Тестовая, дом 1",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 2,
        # Дата доставки должна быть в будущем.
        "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
        "comment": "API autotest",
    }
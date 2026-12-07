import secrets
import string
from datetime import date, timedelta


# ID и track, которые не должны соответствовать существующим ресурсам.
NON_EXISTENT_ID = 999_999_999
NON_EXISTENT_TRACK = "999999999"

# Ожидаемые сообщения API для ошибок валидации.
ERROR_COURIER_CREATE_REQUIRED = (
    "Недостаточно данных для создания учетной записи"
)
ERROR_COURIER_DUPLICATE_LOGIN = (
    "Этот логин уже используется. Попробуйте другой."
)
ERROR_COURIER_LOGIN_REQUIRED = "Недостаточно данных для входа"
ERROR_COURIER_NOT_FOUND = "Учетная запись не найдена"
ERROR_DELETE_COURIER_NOT_FOUND = "Курьера с таким id нет."
ERROR_ACCEPT_MISSING_DATA = "Недостаточно данных для поиска"
ERROR_ACCEPT_COURIER_NOT_FOUND = "Курьера с таким id не существует"
ERROR_ACCEPT_ORDER_NOT_FOUND = "Заказа с таким id не существует"
ERROR_ORDER_TRACK_MISSING = "Недостаточно данных для поиска"
ERROR_ORDER_TRACK_NOT_FOUND = "Заказ не найден"


def generate_random_string(length=10):
    """Генерирует случайную строку из строчных латинских букв."""
    return "".join(
        secrets.choice(string.ascii_lowercase)
        for _ in range(length)
    )


def generate_courier_data():
    """Готовит данные нового курьера с уникальными логином и паролем."""
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string(),
    }


def generate_order_data():
    """Готовит валидное тело запроса для создания заказа."""
    return {
        "firstName": "Вася",
        "lastName": "Печкин",
        "address": "Москва, улица Тестовая, дом 1",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 2,
        # Дата доставки должна быть в будущем.
        "deliveryDate": (date.today() + timedelta(days=1)).isoformat(),
        "comment": "API autotest",
    }
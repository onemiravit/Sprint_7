BASE_URL = 'https://qa-scooter.praktikum-services.ru'
REQUEST_TIMEOUT = (10, 60)

COURIER_LOGIN_URL = f'{BASE_URL}/api/v1/courier/login'
CREATE_COURIER_URL = f'{BASE_URL}/api/v1/courier'
DELETE_COURIER_URL = CREATE_COURIER_URL

CREATE_ORDER_URL = f'{BASE_URL}/api/v1/orders'
ORDER_LIST_URL = CREATE_ORDER_URL
ACCEPT_ORDER_URL = f'{BASE_URL}/api/v1/orders/accept'
ORDER_TRACK_URL = f'{BASE_URL}/api/v1/orders/track'
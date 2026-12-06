# Sprint_7

## О проекте

API-тесты для сервиса заказа самокатов Яндекс Самокат. Проект написан на Python с использованием `pytest`, `requests` и `allure-pytest`.

Тесты проверяют основные сценарии работы с курьерами и заказами:

- создание, авторизация и удаление курьера;
- обязательные поля и обработка несуществующих данных;
- создание заказа с разными вариантами цвета;
- получение списка и одного заказа;
- принятие заказа курьером.

## Стек технологий

- Python 3
- pytest
- requests
- Faker
- python-dotenv
- Allure TestOps для формирования отчёта через `allure-pytest`

## Структура проекта

```text
Sprint_7/
├── conftest.py            # Общие fixtures pytest
├── data.py                # Генераторы тестовых данных
├── urls.py                # Базовый URL и адреса API-ручек
├── methods/
│   └── api_methods.py     # Методы HTTP-запросов к API
├── tests/
│   ├── test_courier_create.py
│   ├── test_courier_login.py
│   ├── test_courier_delete.py
│   ├── test_orders.py
│   ├── test_order_accept.py
│   └── test_order_by_track.py
├── allure-results/        # Результаты запуска тестов Allure
└── requirements.txt
```

## Установка

Клонируйте проект и перейдите в его каталог:

```powershell
git clone <URL_РЕПОЗИТОРИЯ>
cd Sprint_7
```

Создайте и активируйте виртуальное окружение:

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

Установите зависимости:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Запуск тестов

Запустить все тесты:

```powershell
pytest
```

Запустить тесты с сохранением результатов для Allure:

```powershell
pytest --alluredir=allure-results
```

Запустить отдельный файл тестов:

```powershell
pytest tests/test_courier_create.py
```

Запустить тесты с подробным выводом:

```powershell
pytest -v
```

## Allure-отчёт

Чтобы показать HTML-отчёт локально, должна быть установлена утилита Allure CLI:

```powershell
allure serve allure-results
```

Папка `allure-results` содержит сырые результаты тестового запуска и обновляется при следующем запуске с параметром `--alluredir`.

## Особенности тестов

- Адреса ручек хранятся в [urls.py](urls.py).
- HTTP-запросы вынесены в [methods/api_methods.py](methods/api_methods.py).
- Тестовые данные создаются в [data.py](data.py).
- Созданные курьеры удаляются автоматически через fixtures из [conftest.py](conftest.py).
- Для запросов задан таймаут в 50 секунд.
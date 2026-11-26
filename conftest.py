
import pytest
from helpers.api_client import ApiClient

api = ApiClient()


@pytest.fixture(scope="function")
def user_data():
    """Генерирует уникальные данные для каждого теста."""
    import time

    return {
        "email": f"test_{int(time.time() * 1000)}@yandex.ru",
        "password": "password123",
        "name": "TestUser"
    }


@pytest.fixture(scope="function")
def user_cleanup():
    """Удаляет пользователей, созданных непосредственно в тестах."""
    tokens = []
    yield tokens.append

    for token in tokens:
        api.delete_user(token)


@pytest.fixture(scope="function")
def created_user(user_data):
    """Создает пользователя перед тестом и удаляет его после."""
    response = api.create_user(user_data)
    token = response.json().get("accessToken")

    yield token

    if token:
        api.delete_user(token)


@pytest.fixture(scope="function")
def auth_token(created_user):
    """Возвращает accessToken авторизованного пользователя."""
    return created_user

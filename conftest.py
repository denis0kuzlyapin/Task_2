import pytest

from api import User
from helpers import GenDataForUser


@pytest.fixture
def delete_user_after_test():

    token_user = []

    yield token_user

    for token in token_user:
        User.delete_user(token)


@pytest.fixture
def auth_token():
    # Фикстура возвращает токен авторизованного пользователя
    login_payload = GenDataForUser.user_payload_static_credentials()
    login_response = User.login_user(login_payload)
    token = login_response.json()["accessToken"]
    return token


@pytest.fixture(scope="function")
def created_user_and_del():
    payload = GenDataForUser.user_payload()
    response = User.create_user(payload)
    token = response.json()["accessToken"]
    email = payload["email"]
    name = payload["name"]
    yield {"token": token, "email": email, "name": name, "response": response}
    # Удаление после всех тестов
    User.delete_user(token)

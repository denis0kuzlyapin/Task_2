import allure
import pytest

from api import User
from helpers import GenDataForUser 


class TestPositiveLoginUser:

    @allure.title("Запрос на авторизацию пользователя")
    @allure.description("Тест проверяет возможность авторизации пользователя")
    def test_login_user(self):
        payload = GenDataForUser.user_payload_static_credentials()
        response = User.login_user(payload)
        response_data = response.json()
        assert response.status_code == 200
        assert response_data["success"] is True
        assert "email" in response_data["user"]
        assert "name" in response_data["user"]
        assert "accessToken" in response_data
        assert "refreshToken" in response_data
        
        
class TestNegativeLoginUser:
    @allure.title("Запрос на авторизацию пользователя без одного обязательного поля")
    @allure.description(
        "Тест проверяет возможность авторизации пользователя без одного обязательного поля"
    )
    @pytest.mark.parametrize("field", ["email", "password"])
    def test_login_user_without_one_field_error(self, field):
        payload = GenDataForUser.user_payload_static_credentials()
        copy_payload = payload.copy()
        copy_payload.pop(field)
        response = User.login_user(copy_payload)
        assert response.status_code == 401

    @allure.title("Запрос на авторизацию пользователя c несуществующей парой логин-пароль")
    @allure.description(
        "Тест проверяет возможность авторизации пользователя c несуществующей парой логин-пароль"
    )
    def test_login_user_nonexistent_credentials_error(self):
        payload = GenDataForUser.user_payload_static_nonexistent_credentials()
        response = User.login_user(payload)
        assert response.status_code == 401

    @allure.title("Запрос на авторизацию пользователя c несуществующим паролем")
    def test_login_wrong_password_error(self):
        payload = GenDataForUser.user_payload_static_credentials()
        wrong_payload = payload.copy()
        wrong_payload["password"] = wrong_payload["password"] + "wrong"
        response = User.login_user(wrong_payload)
        assert response.status_code == 401

    @allure.title("Запрос на авторизацию пользователя c несуществующим логином")
    def test_login_wrong_password_error(self):
        payload = GenDataForUser.user_payload_static_credentials()
        wrong_payload = payload.copy()
        wrong_payload["email"] = wrong_payload["email"] + "wrong"
        response = User.login_user(wrong_payload)
        assert response.status_code == 401
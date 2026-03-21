import allure
import pytest

from api import User
from helpers import GenDataForUser


class TestPositiveCreatingUser:

    @allure.title("Отправка запроса на регистрацию пользователя")
    @allure.description(
        "Тест проверяет возможность создания пользователя, а также тело ответа и статус код в рамках одного запроса"
    )
    def test_create_user(self, delete_user_after_test):
        with allure.step("Создаем юзера"):
            payload = GenDataForUser.user_payload()
            response = User.create_user(payload)
            response_data = response.json()
            token = response_data["accessToken"]

            # Добавляем accessToken в список фикстуры для удаления юзера
            delete_user_after_test.append(token)

        with allure.step("Проверим успешность вызова"):
            assert response.status_code == 200
            assert response_data["success"] is True

        with allure.step("Проверяем, что вернулись все необходимые поля"):
            assert "email" in response_data["user"]
            assert "name" in response_data["user"]
            assert "accessToken" in response_data
            assert "refreshToken" in response_data


class TestNegativeCreatingUser:

    @allure.title("Попытка создания двух одинаковых пользователей")
    @allure.description(
        "Тест проверяет отсутствие возможности создания двух одинаковых пользователей"
    )
    def test_double_create_user_error(self, delete_user_after_test):
        payload = GenDataForUser.user_payload()

        with allure.step("Создаем юзера первый раз"):
            response_1 = User.create_user(payload)
            token = response_1.json()[
                "accessToken"
            ]  # сохраняем токен для удаления юзера
            delete_user_after_test.append(token)

        with allure.step("Пытаемся создать второго такого же юзера"):
            response_2 = User.create_user(payload)
            response_data = response_2.json()

        with allure.step("Проверяем код и тело ответа"):
            assert response_2.status_code == 403
            assert response_data["success"] is False
            assert response_data["message"] == "User already exists"

    @allure.title("Попытка создания пользователя без передачи всех обязательных полей")
    @allure.description(
        "Тест проверяет отсутствие возможности создания пользователя без передачи всех обязательных полей"
    )
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_without_mandatory_field_error(self, field):
        with allure.step("Пытаемся создать пользователя без передачи одного поля"):
            payload = GenDataForUser.user_payload()
            copy_payload = payload.copy()
            copy_payload.pop(field)
            response = User.create_user(copy_payload)
            response_data = response.json()

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 403
            assert response_data["success"] is False
            assert (
                response_data["message"]
                == "Email, password and name are required fields"
            )

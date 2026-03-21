import allure
import pytest

from api import User
from helpers import GenDataForUser


class TestPositiveChangeDataUser:

    @pytest.mark.parametrize(
        "field_to_update, new_value",
        [
            ("name", GenDataForUser.generate_random_string(7)),
            ("email", f"new_{GenDataForUser.generate_random_string(7)}@test.ru"),
        ],
    )
    @allure.title("Изменение данных авторизованного пользователя")
    def test_change_data_user(self, created_user_and_del, field_to_update, new_value):

        with allure.step(
            "Создаем новые значения для передачи их в теле запроса на изменение"
        ):
            token = created_user_and_del["token"]
            payload_path = {field_to_update: new_value}
            response_path = User.change_data_user(token, payload_path)
            r_str = response_path.json()

        with allure.step("Проверяем статус код и поле success"):
            assert response_path.status_code == 200
            assert r_str["success"] is True

        with allure.step(
            "Проверяем, что изменение name не меняет email в ответе и наоборот"
        ):
            if field_to_update != "email":
                assert r_str["user"]["email"] == created_user_and_del["email"]
                assert r_str["user"]["name"] == new_value

            else:
                assert r_str["user"]["email"] == new_value
                assert r_str["user"]["name"] == created_user_and_del["name"]

    @allure.title("Изменение пароля авторизованного пользователя")
    def test_change_password(self, created_user_and_del):

        token = created_user_and_del["token"]

        with allure.step("Меняем пароль"):
            new_password = "NewPassword123"
            response_patch = User.change_data_user(token, {"password": new_password})

        with allure.step("Авторизуемся с нвоым паролем"):
            login_payload = {
                "email": created_user_and_del["email"],
                "password": new_password,
            }
            login_response = User.login_user(login_payload)

        with allure.step("Проверяем статус код и поле success для метода path"):
            assert response_patch.status_code == 200
            assert response_patch.json()["success"] is True

        with allure.step(
            "Проверяем статус код и поле success для метода login (с нвоым паролем)"
        ):
            assert login_response.status_code == 200
            assert login_response.json()["success"] is True


class TestNegativeChangeDataUser:

    @pytest.mark.parametrize(
        "field_to_update, new_value",
        [
            ("name", GenDataForUser.generate_random_string(7)),
            ("email", f"new_{GenDataForUser.generate_random_string(7)}@test.ru"),
            ("password", f"New{GenDataForUser.generate_random_string(7)}123"),
        ],
    )
    @allure.title("Изменение данных авторизованного пользователя")
    def test_change_data_user(self, delete_user_after_test, field_to_update, new_value):

        with allure.step(
            "Создаем новые значения для передачи их в теле запроса на изменение без передачи token"
        ):
            token_user = None
            payload_path = {field_to_update: new_value}
            response_path = User.change_data_user(token_user, payload_path)
            r_str = response_path.json()

        with allure.step("Проверяем статус код, поле message и поле success"):
            assert response_path.status_code == 401
            assert r_str["success"] is False
            assert r_str["message"] == "You should be authorised"

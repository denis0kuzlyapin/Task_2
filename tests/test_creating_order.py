import allure
import random

from api import Order


class TestPositiveCreateOrder:

    @allure.title("Создание заказа с одним ингредиентом авторизованным пользователем")
    def test_create_order_with_one_ingredient_by_auth_user(self, auth_token):

        with allure.step("Получаем ингредиенты и сохраняем случайный id ингредиента"):
            response_ingredients = Order.get_ingredients()
            random_index = random.randint(0, 3)
            ingredient = response_ingredients.json()["data"][random_index]["_id"]
            ingredient_data = response_ingredients.json()["data"][random_index]

        with allure.step("Создаем заказ, передав id ингредиента и токен юзера"):
            order_payload = {"ingredients": [ingredient]}
            response_order = Order.create_order(order_payload, auth_token)
            r_str = response_order.json()

        with allure.step(
            "Проверяем поле success, статус код запроса на получение ингредиента и создание заказа"
        ):
            assert r_str["success"] is True
            assert response_ingredients.status_code == 200
            assert response_order.status_code == 200

        with allure.step(
            "Сравниваем информацию о заказе в create_order() с get_ingredients()"
        ):
            assert r_str["order"]["ingredients"][0] == ingredient_data

        with allure.step("Првоеряем, что в ответе есть поле number и оно не пустое"):
            assert "number" in r_str["order"]
            assert r_str["order"]["number"] is not None

    @allure.title("Создание заказа с одним ингредиентом неавторизованным пользователем")
    def test_create_order_with_one_ingredient_by_not_auth_user(self):

        with allure.step("Получаем ингредиенты и сохраняем случайный id ингредиента"):
            response_ingredients = Order.get_ingredients()
            random_index = random.randint(0, 3)
            ingredient = response_ingredients.json()["data"][random_index]["_id"]

        with allure.step("Создаем заказ, передав id ингредиента"):
            order_payload = {"ingredients": [ingredient]}
            response_order = Order.create_order_by_not_auth_user(order_payload)
            r_str = response_order.json()

        with allure.step(
            "Проверяем поле success, статус код запроса на получение ингредиента и создание заказа"
        ):
            assert r_str["success"] is True
            assert response_ingredients.status_code == 200
            assert response_order.status_code == 200

        with allure.step("Проверяем, что в ответе есть поле number и оно не пустое"):
            assert "number" in r_str["order"]
            assert r_str["order"]["number"] is not None


class TestNegativeCreateOrder:

    @allure.title(
        "Создание заказа с неверным хэшем ингредиента авторизованным пользователем"
    )
    def test_create_order_with_nonexistent_ingredient_by_auth_user_error(
        self, auth_token
    ):

        with allure.step("Получаем ингредиенты и сохраняем случайный id ингредиента"):
            response_ingredients = Order.get_ingredients()
            real_hash = response_ingredients.json()["data"][0]["_id"]
            invalid_hash = real_hash[:-1] + "x"

        with allure.step(
            "Создаем заказ, передав неверный id ингредиента и токен юзера"
        ):
            order_payload = {"ingredients": [invalid_hash]}
            response_order = Order.create_order(order_payload, auth_token)

        with allure.step(
            "Проверяем статус код запроса на получение ингредиента и создание заказа"
        ):
            assert response_ingredients.status_code == 200
            assert response_order.status_code == 500

    @allure.title("Создание заказа без ингредиентов авторизованным пользователем")
    def test_create_order_without_ingredient_by_auth_user_error(self, auth_token):

        with allure.step(
            "Создаем заказ, передав None вместо id ингредиента и токен юзера"
        ):
            order_payload = {"ingredients": None}
            response_order = Order.create_order(order_payload, auth_token)

        with allure.step(
            "Проверяем статус код запроса на получение ингредиента и создание заказа"
        ):
            assert response_order.status_code == 400

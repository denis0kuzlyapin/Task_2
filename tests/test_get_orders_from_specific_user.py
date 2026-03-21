import allure

from api import Order


@allure.title(
        "Получение списка заказов конкретного авторизованного пользователя"
    )
class TestPositiveGetOrders:

    def test_get_orders_by_auth_user(self,auth_token):
        
        with allure.step("Получить список заказов авторизованного пользователя, передав токен"):
            response = Order.get_user_orders(auth_token)
            r_str = response.json()
        
        with allure.step("Проверим, что запрос успешен"):    
            assert response.status_code == 200
            assert r_str["success"] is True
        
        with allure.step("Проверим, что в ответе есть поле orders и это список"):
            assert "orders" in r_str
            assert isinstance(r_str["orders"], list)
        
        with allure.step("Проверим, что если в списке есть минимум 1 заказ, то он содержит поле number и оно не пустое"):    
            if len(r_str["orders"]) > 0:
                assert "number" in r_str["orders"][0]
                assert  r_str["orders"][0]["number"] is not None

   
class TestNegativeGetOrders:
    
    @allure.title(
        "Получение списка заказов конкретного авторизованного пользователя"
    )
    def test_get_orders_by_not_auth_user_error(self):
        
        with allure.step("Получить список заказов авторизованного пользователя, передав токен"):
            response = Order.get_user_orders(None)
            r_str = response.json()
        
        with allure.step("Проверим, что запрос неуспешен и сервер вернул сообщение об ошибке"):    
            assert response.status_code == 401
            assert r_str["success"] is False
            assert r_str["message"] == "You should be authorised"
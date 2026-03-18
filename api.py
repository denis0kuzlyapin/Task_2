import requests
from constants import *


class User:
    
    def create_user(payload):
        return requests.post(f'{Url.BASE_URL}{Endpoint.USER_CREATE}',json=payload)
    
    def login_user(payload):
        return requests.post(f'{Url.BASE_URL}{Endpoint.USER_LOGIN}',json=payload)
    
    def get_data_user(token_user):
        return requests.get(f'{Url.BASE_URL}{Endpoint.USER_LOGIN}'/{token_user})
    
    def change_data_user(payload):
        return requests.patch(f'{Url.BASE_URL}{Endpoint.PATCH_USER_DATA}',json=payload)
    
    def delete_user(token_user):
        return requests.delete(f"{Url.BASE_URL}{Endpoint.DEL_USER}/{token_user}")
    

class Order:
    
    def create_order(payload):
        return requests.post(f'{Url.BASE_URL}{Endpoint.ORDER_CREATE}',json=payload)
    
    def get_user_orders(payload):
        return requests.get(f'{Url.BASE_URL}{Endpoint.ORDER_CREATE}')
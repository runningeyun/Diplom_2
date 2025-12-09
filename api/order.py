import requests
import allure
from urls import Urls


class OrderApi:

    @staticmethod
    @allure.step('Отправка POST запроса на создание заказа')
    def create_order(ingredients=None, token=None):
        return requests.post(Urls.ORDER, json=ingredients, headers=token)

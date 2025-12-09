import requests
import allure
from helpers import get_token_header
from data import Body
from urls import Urls


class UserApi:

    @staticmethod
    @allure.step('Отправка POST запроса на регистрацию пользователя')
    def register_user(body):
        return requests.post(Urls.REGISTER, json=body)

    @staticmethod
    @allure.step('Запрос DELETE для удаления пользователя')
    def delete_user(email, password):
        login = UserApi.login({'email': email, 'password': password})
        header = get_token_header(login)
        return requests.delete(Urls.USER, headers=header)

    @staticmethod
    @allure.step('Отправка POST запроса для авторизации')
    def login(body):
        payload = Body.LOGIN_USER_BODY.copy()
        payload['email'] = body['email']
        payload['password'] = body["password"]
        return requests.post(Urls.LOGIN, json=payload)

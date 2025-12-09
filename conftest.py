import pytest
import allure
from helpers import generate_user_data
from api.user import UserApi


@pytest.fixture(scope='function')
@allure.step('Создание пользователя')
def create_user():
    return generate_user_data()


@pytest.fixture(scope='function')
@allure.step('Регистрация пользователя')
def registered_user(create_user):
    user_data = create_user
    UserApi.register_user(user_data)
    return user_data


@pytest.fixture(scope='function')
def cleanup_user():
    def _delete_user(email, password):
        UserApi.delete_user(email=email, password=password)
    return _delete_user

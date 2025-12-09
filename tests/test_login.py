import allure
import pytest
from data import ResponseMessages
from api.user import UserApi


class TestUserLogin:

    @allure.title('Успешная авторизация пользователя')
    @allure.description('Проверка успешного входа в аккаунт зарегистрированного пользователя')
    def test_login_user_success(self, registered_user, cleanup_user):
        response = UserApi.login(registered_user)

        assert response.status_code == 200
        assert response.json()["success"] == ResponseMessages.SUCCESS
        cleanup_user(email=registered_user['email'], password=registered_user['password'])

    @allure.title('Авторизация пользователя с неверным обязательным полем')
    @allure.description('Проверка появления ошибки при авторизации с неверным указанием почты или пароля')
    @pytest.mark.parametrize('wrong_field', ['email', 'password'])
    def test_login_user_with_wrong_required_field(self, registered_user, cleanup_user, wrong_field):
        modified_data = registered_user.copy()
        modified_data[wrong_field] = modified_data[wrong_field] + 'aaa'
        response = UserApi.login(modified_data)

        assert response.status_code == 401
        assert response.json()["message"] == ResponseMessages.WRONG_FIELD
        cleanup_user(email=registered_user['email'], password=registered_user['password'])

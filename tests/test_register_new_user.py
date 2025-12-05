import allure
import pytest
from api.user import UserApi
from data import ResponseMessages, Body


class TestRegisterUser:

    @allure.title('Регистрация уникального пользователя')
    @allure.description('Успешная регистрация нового пользователя при заполнении обязательных полей')
    def test_register_new_user_success(self, create_user, cleanup_user):
        response = UserApi.register_user(create_user)

        assert response.status_code == 200
        assert response.json()['success'] == ResponseMessages.SUCCESS
        cleanup_user(email=create_user['email'], password=create_user['password'])

    @allure.title('Регистрация существующего пользователя')
    @allure.description('Проверка появления ошибки при использовании данных уже зарегистрированного пользователя')
    def test_register_already_registrated_user(self, registered_user, cleanup_user):
        response = UserApi.register_user(registered_user)

        assert response.status_code == 403
        assert response.json()["message"] == ResponseMessages.USER_EXIST
        cleanup_user(email=registered_user['email'], password=registered_user['password'])

    @allure.title('Регистрация без указания одного из обязательных полей')
    @allure.description('Проверка появления ошибки 403 при отсутствии одного из обязательный полей (имя, почта, пароль)')
    @pytest.mark.parametrize('missing_field, value', [
        ('email', Body.REGISTER_USER_BODY['email']),
        ('password', Body.REGISTER_USER_BODY['password']),
        ('name', Body.REGISTER_USER_BODY['name'])
        ])
    def test_register_user_without_required_field(self, create_user, missing_field, value):
        payload = create_user.copy()
        payload.pop(missing_field, value)
        response = UserApi.register_user(payload)

        assert response.status_code == 403
        assert response.json()["message"] == ResponseMessages.MISSING_FIELD

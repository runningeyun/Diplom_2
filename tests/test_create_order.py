import allure
from api.user import UserApi
from api.order import OrderApi
from helpers import get_token_header
from data import OrderData, ResponseMessages


class TestOrderCreation:

    @allure.title('Создание заказа с ингредиентами авторизированным пользователем')
    @allure.description('Проверка, что авторизированный пользователь может сделать заказ с ингредиентами')
    def test_order_creation(self, registered_user, cleanup_user):
        user_login = UserApi.login(registered_user)
        header = get_token_header(user_login)
        response = OrderApi.create_order(OrderData.INGREDIENTS, header)

        assert response.status_code == 200
        assert response.json()["success"] == ResponseMessages.SUCCESS
        cleanup_user(email=registered_user['email'], password=registered_user['password'])

    @allure.title('Создание заказа не авторизированным пользователем')
    @allure.description('Проверка, что не авторизированный пользователь не может сделать заказ')
    @allure.issue('Баг в коде и теле ответа. Ожидается ответ 401, заказ не создается без авторизации. Приходит 200 и заказ создается')
    def test_order_creation_without_authorization(self):
        response = OrderApi.create_order(OrderData.INGREDIENTS)

        assert response.status_code == 401
        assert response.json()["message"] == ResponseMessages.ORDER_WITHOUT_AUTHORIZATION

    @allure.title('Создание заказа без ингредиентов авторизированным пользователем')
    @allure.description('Проверка, что авторизированный пользователь не может создать заказ без ингредиентов')
    def test_order_creation_without_ingredients(self, registered_user, cleanup_user):
        user_login = UserApi.login(registered_user)
        header = get_token_header(user_login)
        response = OrderApi.create_order(token=header)

        assert response.status_code == 400
        assert response.json()["message"] == ResponseMessages.ORDER_WITHOUT_INGREDIENTS
        cleanup_user(email=registered_user['email'], password=registered_user['password'])

    @allure.title('Создание заказа с неверным хешем ингредиента авторизированным пользователем')
    @allure.description('Проверка, что авторизированный пользователь не может создать заказ с неверным хешем ингредиента')
    def test_order_creation_with_wrong_ingredient_hash(self, registered_user, cleanup_user):
        user_login = UserApi.login(registered_user)
        header = get_token_header(user_login)
        response = OrderApi.create_order(OrderData.WRONG_INGREDIENTS, token=header)

        assert response.status_code == 500
        cleanup_user(email=registered_user['email'], password=registered_user['password'])

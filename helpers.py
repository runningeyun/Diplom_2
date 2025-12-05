import allure
from faker import Faker
from data import Body


@allure.step('Генерация данных пользователя')
def generate_user_data():
    payload = Body.REGISTER_USER_BODY.copy()
    fake = Faker('ru_RU')
    payload['email'] = fake.email()
    payload['password'] = fake.password()
    payload['name'] = fake.name()
    return payload


def get_token_header(user):
    header = {"Authorization": user.json().get('accessToken')}
    return header

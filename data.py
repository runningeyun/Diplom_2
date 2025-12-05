class Body:

    REGISTER_USER_BODY = {
        'email': 'test-data@yandex.ru',
        'password': '1234567',
        'name': 'Username'
        }

    LOGIN_USER_BODY = {
        'email': 'test_data@yandex.ru',
        'password': '1234567'
        }


class ResponseMessages:

    SUCCESS = True
    USER_EXIST = 'User already exists'
    MISSING_FIELD = 'Email, password and name are required fields'
    WRONG_FIELD = 'email or password are incorrect'
    ORDER_WITHOUT_AUTHORIZATION = 'You should be authorised'
    ORDER_WITHOUT_INGREDIENTS = 'Ingredient ids must be provided'


class OrderData:

    INGREDIENTS = {
        "ingredients":
        ["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa6f", "61c0c5a71d1f82001bdaaa72"]
        }

    WRONG_INGREDIENTS = {
        "ingredients":
        ["111111111111111111111111", "010101010101010111000110", "fkfbfbfirr83r323qwqwk443"]
        }

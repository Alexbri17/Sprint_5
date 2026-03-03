"""
Константы для тестов Stellar Burgers
"""


class UserData:
    """Данные пользователя"""
    NAME = "AlexBrilevskiy"
    EMAIL = "AlexBrilevskiy39@gmail.com"
    VALID_PASSWORD = "Yandex39"
    INVALID_PASSWORD = "12345"  # 5 символов


class Urls:
    """URL сайта"""
    BASE_URL = "https://stellarburgers.education-services.ru/"  
    MAIN = BASE_URL
    LOGIN = f"{BASE_URL}login"
    REGISTER = f"{BASE_URL}register"
    FORGOT_PASSWORD = f"{BASE_URL}forgot-password"
    PROFILE = f"{BASE_URL}account/profile"
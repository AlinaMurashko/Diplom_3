import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from data import TestData
from helpers import generate_random_string
from pages.auth_page import AuthPage
from pages.register_page import RegisterPage


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    """Фикстура для запуска тестов в разных браузерах"""
    browser_name = request.param

    if browser_name == "chrome":
        options = ChromeOptions()
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        driver = webdriver.Firefox(options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    driver.maximize_window()

    yield driver

    driver.quit()

@pytest.fixture
def registered_user(driver):
    """Фикстура для создания тестового пользователя через UI"""
    unique_id = generate_random_string(8)

    # Генерируем уникальные данные для пользователя
    user_data = {
        'name': f"{TestData.USER_NAME}_{unique_id}",
        'email': f"testuser_{unique_id}@example.com",
        'password': TestData.USER_PASSWORD
    }

    register_page = RegisterPage(driver)

    # Регистрируем пользователя
    register_page.register_user(
        user_data['name'],
        user_data['email'],
        user_data['password']
    )

    return user_data

@pytest.fixture
def logged_in_user(driver, registered_user):
    """Фикстура для авторизованного пользователя"""
    auth_page = AuthPage(driver)
    auth_page.login(registered_user['email'], registered_user['password'])
    return registered_user

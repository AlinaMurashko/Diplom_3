from selenium.webdriver.common.by import By


class AuthPageLocators:
    # Поля ввода
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")

    # Кнопки
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    LOGIN_MAIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")

from selenium.webdriver.common.by import By


class RegisterPageLocators:
    # Поля ввода
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")

    # Кнопки
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")

from locators.auth_page_locators import AuthPageLocators
from pages.base_page import BasePage
from urls import Urls

class AuthPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = Urls.LOGIN_PAGE

    def open(self):
        self.driver.get(self.url)

    def login(self, email, password):
        self.open()
        self.send_keys(AuthPageLocators.EMAIL_INPUT, email)
        self.send_keys(AuthPageLocators.PASSWORD_INPUT, password)
        self.click_element(AuthPageLocators.LOGIN_BUTTON)
        self.wait_for_element_invisible(AuthPageLocators.LOGIN_BUTTON)

    def login_from_main(self):
        self.click_element(AuthPageLocators.LOGIN_MAIN_BUTTON)

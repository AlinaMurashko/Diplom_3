from locators.register_page_locators import RegisterPageLocators
from pages.base_page import BasePage
from urls import Urls

class RegisterPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = Urls.REGISTER_PAGE

    def open(self):
        self.driver.get(self.url)

    def register_user(self, name, email, password):
        self.open()
        self.send_keys(RegisterPageLocators.NAME_INPUT, name)
        self.send_keys(RegisterPageLocators.EMAIL_INPUT, email)
        self.send_keys(RegisterPageLocators.PASSWORD_INPUT, password)
        self.click_element(RegisterPageLocators.REGISTER_BUTTON)
        self.wait_for_element_invisible(RegisterPageLocators.REGISTER_BUTTON)

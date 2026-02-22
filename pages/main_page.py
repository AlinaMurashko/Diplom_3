from selenium.webdriver.common.action_chains import ActionChains

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from urls import Urls

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = Urls.MAIN_PAGE

    def open(self):
        self.driver.get(self.url)

    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    def click_ingredient(self, ingredient_locator):
        self.click_element(ingredient_locator)

    def is_ingredient_modal_displayed(self):
        return self.is_element_visible(MainPageLocators.INGREDIENT_MODAL)

    def close_ingredient_modal(self):
        self.click_element(MainPageLocators.CLOSE_INGREDIENT_MODAL_BUTTON)

    def is_modal_closed(self):
        return self.wait_for_element_invisible(MainPageLocators.INGREDIENT_MODAL)

    def get_ingredient_counter(self, counter_locator):
        return int(self.get_text(counter_locator))

    def add_ingredient_to_order(self, ingredient_locator):
        ingredient = self.find_element(ingredient_locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView();", ingredient
        )
        order_button = self.find_element(MainPageLocators.PLACE_ORDER_BUTTON)

        actions = ActionChains(self.driver)
        actions.click_and_hold(ingredient).move_to_element(order_button).release().perform()

    def click_place_order(self):
        self.click_element(MainPageLocators.PLACE_ORDER_BUTTON)

    def get_order_number_from_modal(self):
        return self.get_text(MainPageLocators.ORDER_NUMBER)

    def close_order_modal(self):
        self.click_element(MainPageLocators.CLOSE_ORDER_MODAL)

    def create_order_with_ingredients(self):
        self.add_ingredient_to_order(MainPageLocators.INGREDIENT_BUN)
        self.add_ingredient_to_order(MainPageLocators.INGREDIENT_SAUCE)
        self.add_ingredient_to_order(MainPageLocators.INGREDIENT_FILLING)
        self.click_place_order()
        self.wait_for_element_visible(MainPageLocators.ORDER_MODAL)
        # Ждем, пока исчезнет изображение загрузки
        self.wait_for_element_invisible(MainPageLocators.ORDER_MODAL_LOADING_IMAGE)

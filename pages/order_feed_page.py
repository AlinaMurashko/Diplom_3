from locators.order_feed_locatos import OrderFeedLocators
from pages.base_page import BasePage
from urls import Urls

class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = Urls.ORDER_FEED_PAGE

    def open(self):
        self.driver.get(self.url)

    def get_total_orders_count(self):
        return int(self.get_text(OrderFeedLocators.TOTAL_ORDERS_COUNTER))

    def get_today_orders_count(self):
        return int(self.get_text(OrderFeedLocators.TODAY_ORDERS_COUNTER))

    def get_orders_in_progress(self):
        elements = self.find_elements(OrderFeedLocators.ORDERS_IN_PROGRESS)
        return [el.text.lstrip('0') for el in elements]

    def is_order_in_progress(self, order_number):
        orders = self.get_orders_in_progress()
        return str(order_number) in orders

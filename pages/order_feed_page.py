from locators.order_feed_locatos import OrderFeedLocators
from pages.base_page import BasePage
from urls import Urls

class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = Urls.ORDER_FEED_PAGE

    def open(self):
        self.get_url(self.url)

    def get_total_orders_count(self):
        return int(self.get_text(OrderFeedLocators.TOTAL_ORDERS_COUNTER))

    def get_today_orders_count(self):
        return int(self.get_text(OrderFeedLocators.TODAY_ORDERS_COUNTER))

    def get_orders_in_progress(self):
        return self.get_text_and_strip_zeros(OrderFeedLocators.ORDERS_IN_PROGRESS)

    def is_order_in_progress(self, order_number):
        orders = self.get_orders_in_progress()
        return str(order_number) in orders

    def wait_for_order_in_progress(self, order_number):
        """Ожидание появления заказа в разделе 'В работе'"""
        self.wait.until(
            lambda _: str(order_number) in self.get_orders_in_progress(),
            f"Order {order_number} did not appear in 'In Progress' section"
        )
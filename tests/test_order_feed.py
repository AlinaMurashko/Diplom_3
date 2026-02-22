import time

import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

@allure.feature("Фунцкиональность 'Ленты Заказов'")
class TestOrderFeed:

    @allure.title("Проверка увеличения счетчика всех заказов после создания нового заказа")
    def test_total_orders_counter_increases(self, driver, logged_in_user):
        order_feed_page = OrderFeedPage(driver)
        with allure.step(f"Открываем страницу '{order_feed_page.url}'"):
            order_feed_page.open()

        with allure.step("Получаем текущее значение счетчика всех заказов"):
            initial_total = order_feed_page.get_total_orders_count()

        with allure.step("Создаем новый заказ"):
            main_page = MainPage(driver)
            main_page.open()
            main_page.create_order_with_ingredients()
            main_page.get_order_number_from_modal()
            main_page.close_order_modal()

        with allure.step("Получаем новое значение счетчика всех заказов"):
            order_feed_page.open()
            updated_total = order_feed_page.get_total_orders_count()

        with allure.step("Проверяем увеличение счетчика"):
            assert updated_total > initial_total

    @allure.title("Проверка увеличения счетчика сегодняшних заказов после создания нового заказа")
    def test_today_orders_counter_increases(self, driver, logged_in_user):
        order_feed_page = OrderFeedPage(driver)
        with allure.step(f"Открываем страницу '{order_feed_page.url}'"):
            order_feed_page.open()

        with allure.step("Получаем текущее значение счетчика сегодняшних заказов"):
            initial_today = order_feed_page.get_today_orders_count()

        with allure.step("Создаем новый заказ"):
            main_page = MainPage(driver)
            main_page.open()
            main_page.create_order_with_ingredients()
            order_number = main_page.get_order_number_from_modal()
            main_page.close_order_modal()

        with allure.step("Проверяем, что созданный заказ появился в списке заказов"):
            order_feed_page = OrderFeedPage(driver)
            order_feed_page.open()

            max_attempts = 10
            for _ in range(max_attempts):
                try:
                    assert order_feed_page.is_order_in_progress(order_number)
                    break
                except AssertionError:
                    time.sleep(1)

        with allure.step("Получаем новое значение счетчика сегодняшних заказов"):
            updated_today = order_feed_page.get_today_orders_count()

        with allure.step("Проверяем увеличение счетчика"):
            assert updated_today > initial_today

    @allure.title("Проверка наличие нового заказа среди заказов в работе")
    def test_order_appears_in_progress(self, driver, logged_in_user):
        with allure.step("Создаем новый заказ"):
            main_page = MainPage(driver)
            main_page.open()
            main_page.create_order_with_ingredients()
            order_number = main_page.get_order_number_from_modal()
            main_page.close_order_modal()

        with allure.step("Проверяем, что созданный заказ появился в списке заказов"):
            order_feed_page = OrderFeedPage(driver)
            order_feed_page.open()

            max_attempts = 10
            for _ in range(max_attempts):
                try:
                    assert order_feed_page.is_order_in_progress(order_number)
                    break
                except AssertionError:
                    time.sleep(1)

            assert order_feed_page.is_order_in_progress(order_number)

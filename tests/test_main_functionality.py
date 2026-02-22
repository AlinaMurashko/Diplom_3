import allure
from locators.main_page_locators import MainPageLocators
from pages.main_page import MainPage
from urls import Urls

@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.title("Проверка перехода на 'Конструктор'")
    def test_navigate_to_constructor(self, driver):
        main_page = MainPage(driver)
        with allure.step(f"Открываем страницу '{main_page.url}'"):
            main_page.open()
        with allure.step(f"Нажимаем на кнпоку 'Конструктор'"):
            main_page.click_constructor()

        with allure.step("Проверяем текущей адрес страницы"):
            assert Urls.MAIN_PAGE in main_page.get_current_url()

    @allure.title("Проверка перехода на 'Ленту Заказов'")
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)
        with allure.step(f"Открываем страницу '{main_page.url}'"):
            main_page.open()
        with allure.step(f"Нажимаем на кнпоку 'Лента Заказов'"):
            main_page.click_order_feed()

        with allure.step("Проверяем текущей адрес страницы"):
            assert Urls.ORDER_FEED_PAGE in main_page.get_current_url()

    @allure.title("Проверка всплывающего окна ингридиента")
    def test_ingredient_modal_opens(self, driver):
        main_page = MainPage(driver)
        with allure.step(f"Открываем страницу '{main_page.url}'"):
            main_page.open()
        with allure.step(f"Нажимаем на ингредиент"):
            main_page.click_ingredient(MainPageLocators.INGREDIENT_BUN)

        with allure.step("Проверяем наличие всплывающего окна"):
            assert main_page.is_ingredient_modal_displayed()

    @allure.title("Проверка закрытия всплывающего через нажатие на крестик")
    def test_ingredient_modal_closes(self, driver):
        main_page = MainPage(driver)
        with allure.step(f"Открываем страницу '{main_page.url}'"):
            main_page.open()
        with allure.step(f"Нажимаем на ингредиент"):
            main_page.click_ingredient(MainPageLocators.INGREDIENT_BUN)

        with allure.step("Закрываем всплывающее окно"):
            main_page.close_ingredient_modal()

        with allure.step("Проверяем, что всплывающее окно закрыто"):
            assert main_page.is_modal_closed()

    @allure.title("Проверка увеличения счетчика ингредиента")
    def test_ingredient_counter_increases(self, driver, logged_in_user):
        main_page = MainPage(driver)
        with allure.step(f"Открываем страницу '{main_page.url}'"):
            main_page.open()

        with allure.step("Получаем текущее значение счетчика ингредиента"):
            initial_count = main_page.get_ingredient_counter(MainPageLocators.BUN_COUNTER)

        with allure.step("Добавляем ингредиент в заказ"):
            main_page.add_ingredient_to_order(MainPageLocators.INGREDIENT_BUN)

        with allure.step("Получаем новое значение счетчика ингредиента"):
            updated_count = main_page.get_ingredient_counter(MainPageLocators.BUN_COUNTER)

        with allure.step("Проверяем увеличение счетчика"):
            assert updated_count > initial_count

from selenium.webdriver.common.by import By

from data import TestData

class MainPageLocators:
    # Кнопки навигации
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")

    # Ингредиенты
    INGREDIENT_BUN = (By.XPATH, f"//p[text()='{TestData.BUN_NAME}']/ancestor::a")
    INGREDIENT_SAUCE = (By.XPATH, f"//p[text()='{TestData.SAUCE_NAME}']/ancestor::a")
    INGREDIENT_FILLING = (By.XPATH, f"//p[text()='{TestData.FILLING_NAME}']/ancestor::a")

    # Счетчики ингредиентов
    BUN_COUNTER = (By.XPATH, f"//p[text()='{TestData.BUN_NAME}']/ancestor::a//div[contains(@class, 'counter')]/p")

    # Модальное окно ингредиента
    INGREDIENT_MODAL = (By.XPATH, "//section[contains(@class, 'modal') and contains(@class, 'opened')]")
    CLOSE_INGREDIENT_MODAL_BUTTON = (By.XPATH, "//section[contains(@class, 'modal')]//button[contains(@class, 'close')]")

    # Кнопка оформления заказа
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # Модальное окно заказа
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'modal') and contains(@class, 'opened')]")
    ORDER_MODAL_LOADING_IMAGE = (By.XPATH, "//img[contains(@class, 'Modal_modal__loading__3534A')]")
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'modal')]//h2")
    CLOSE_ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'modal')]//button[contains(@class, 'close')]")

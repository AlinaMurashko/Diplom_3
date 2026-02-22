from selenium.webdriver.common.by import By


class OrderFeedLocators:
    # Счетчики заказов
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")

    # Раздел "В работе"
    ORDERS_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__1YFem')]/li")

    # Заказы в ленте
    ORDER_NUMBER_IN_FEED = (By.XPATH, "//div[contains(@class, 'order')]//p[@class='text']")

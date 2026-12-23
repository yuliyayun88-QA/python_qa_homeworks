from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class ShopPage:
    """Находим требуемые элементы на странице
    и записываем их для удобства в переменные
    """
    USERNAME_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    ADD_TO_CART_BUTTON = (By.ID, "add-to-cart-{}")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    FIRST_NAME_FIELD = (By.ID, "first-name")
    LAST_NAME_FIELD = (By.ID, "last-name")
    POSTAL_CODE_FIELD = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL_PRICE = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver):
        """Конструктор класса ShopPage.
            :param driver: WebDriver — объект драйвера Selenium
        """
        self.driver = driver
        self.url = "https://www.saucedemo.com/"
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открытие страницы магазина")
    def open(self) -> None:
        """Переходим на страницу магазина
        """
        self.driver.get(self.url)

    @allure.step("Ввод параметров для регистрации")
    def login(self, username: str, password: str) -> None:
        """Ввод данных в поле пользователь и пароль.
            :param username: str — текст поля пользователя,
            :param password: str — текст поля пароль
        """
        self.wait.until(
            EC.visibility_of_element_located(self.USERNAME_FIELD)
        ).send_keys(username)
        self.driver.find_element(*self.PASSWORD_FIELD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    @allure.step("Добавление товара в корзину")
    def add_to_cart(self, item_id: str) -> None:
        locator = (self.ADD_TO_CART_BUTTON[0],
                   self.ADD_TO_CART_BUTTON[1].format(item_id))
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Проверка цифрового ярлыка на корзине")
    def get_cart_count(self) -> str:
        """Смотрим, что на ярлыке корзины обозначился цифровой значек
        количества добавленного товара
        """
        return self.wait.until(
             EC.visibility_of_element_located(self.CART_LINK)).text

    @allure.step("Открытие страницы корзины")
    def open_cart(self) -> None:
        self.driver.find_element(*self.CART_LINK).click()

    @allure.step("Нажатие кнопки CHECKOUT")
    def click_checkout(self) -> None:
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
                        ).click()

    @allure.step("Заполнение формы создания заказа")
    def fill_form(self, first_name: str, last_name: str,
                  postal_code: int) -> None:
        """Ввод данных в поле имя, фамилия и почтовый индекс
            :param first_name: str — текст поля имя
            :param last_name: str — текст поля фамилия
            :param postal_code: int — цифровой почтовый код
        """
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME_FIELD)
        ).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME_FIELD).send_keys(last_name)
        self.driver.find_element(
            *self.POSTAL_CODE_FIELD).send_keys(postal_code)
        self.wait.until(EC.element_to_be_clickable(
            self.CONTINUE_BUTTON)).click()

    @allure.step("Получение итоговой цены")
    def get_total_price(self) -> str:
        self.wait.until(EC.url_contains("/checkout-step-two.html"))
        """Возвращает значение итоговой цены
            за весь добавленный в корзину товар.
            :return: str — текст итоговой цены
            """
        return self.wait.until(
            EC.visibility_of_element_located(self.TOTAL_PRICE)
        ).text

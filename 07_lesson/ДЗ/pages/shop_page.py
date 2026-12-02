from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ShopPage:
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
        self.driver = driver
        self.url = "https://www.saucedemo.com/"
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.url)

    def login(self, username, password):
        self.wait.until(
            EC.visibility_of_element_located(self.USERNAME_FIELD)
        ).send_keys(username)
        self.driver.find_element(*self.PASSWORD_FIELD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def add_to_cart(self, item_id):
        locator = (self.ADD_TO_CART_BUTTON[0],
                   self.ADD_TO_CART_BUTTON[1].format(item_id))
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def get_cart_count(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_LINK)
        ).text

    def open_cart(self):
        self.driver.find_element(*self.CART_LINK).click()

    def click_checkout(self):
        self.wait.until(EC.element_to_be_clickable(
            self.CHECKOUT_BUTTON)).click()

    def fill_form(self, first_name, last_name, postal_code):
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME_FIELD)
        ).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME_FIELD).send_keys(last_name)
        self.driver.find_element(
            *self.POSTAL_CODE_FIELD).send_keys(postal_code)
        self.wait.until(EC.element_to_be_clickable(
            self.CONTINUE_BUTTON)).click()

    def get_total_price(self):
        self.wait.until(EC.url_contains("/checkout-step-two.html"))
        return self.wait.until(
            EC.visibility_of_element_located(self.TOTAL_PRICE)
        ).text

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    DELAY_FIELD = (By.ID, "delay")
    BUTTON = "//span[text()='{}']"
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver):
        self.driver = driver
        self.url = (
            "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
        )
        self.wait = WebDriverWait(self.driver, 47)

    def open(self):
        self.driver.get(self.url)
        self.driver.maximize_window()

    def enter_delay(self, value):
        delay_field = self.driver.find_element(*self.DELAY_FIELD)
        delay_field.clear()
        delay_field.send_keys(value)

    def click_button(self, label):
        locator = By.XPATH, self.BUTTON.format(label)
        self.driver.find_element(*locator).click()

    def wait_for_result(self, text):
        self.wait.until(EC.text_to_be_present_in_element(self.SCREEN, text))

    def get_screen_text(self):
        return self.driver.find_element(*self.SCREEN).text

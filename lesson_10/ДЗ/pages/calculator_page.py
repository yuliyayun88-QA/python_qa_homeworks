from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

CR_url = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"


class CalculatorPage:
    """Находим элементы на странице и записываем их в переменные
    """
    DELAY_FIELD = (By.ID, "delay")
    BUTTON = "//span[text()='{}']"
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver):
        """Конструктор класса CalculatorPage
            :param driver: WebDriver - объект драйвера Selenium
            задаем драйвер с помощью фикстуры, указываем URL для перехода
            и задаем явное ожидание.
        """
        self.driver = driver
        self.url = CR_url
        self.wait = WebDriverWait(self.driver, 47)

    @allure.step("Открытие страницы калькулятора")
    def open(self) -> None:
        """Переходит на страницу приложения
        """
        self.driver.get(self.url)
        """Расширяет окно браузера
        """
        self.driver.maximize_window()

    @allure.step("Установка задержки {value} секунд")
    def enter_delay(self, value) -> int:
        """Устанавливает задержку для выполнения операций на калькуляторе.
            :param value: int — время задержки в секундах
        """
        delay_field = self.driver.find_element(*self.DELAY_FIELD)
        delay_field.clear()
        delay_field.send_keys(value)

    @allure.step("Нажатие кнопки '{button}'")
    def click_button(self, label) -> None:
        """Нажимает на кнопку калькулятора.
            :param button: str — текст на кнопке, которую нужно нажать
        """
        locator = By.XPATH, self.BUTTON.format(label)
        self.driver.find_element(*locator).click()

    @allure.step("Ожидание результата '{text}'")
    def wait_for_result(self, text) -> str:
        """Ожидает появления ожидаемого результата на экране калькулятора.
            :param text: str — ожидаемый результат
        """
        self.wait.until(EC.text_to_be_present_in_element(self.SCREEN, text))

    @allure.step("Получение результата с экрана калькулятора")
    def get_screen_text(self) -> str:
        """Возвращает текущий результат с экрана калькулятора.
            :return: str — текст результата на экране калькулятора
        """
        return self.driver.find_element(*self.SCREEN).text

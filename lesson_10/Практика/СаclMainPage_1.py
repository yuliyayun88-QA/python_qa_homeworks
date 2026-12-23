import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.epic("Калькулятор")
@allure.severity("bloker")
class CalcMainPage:
    @allure.title("Создаем экземпляр класса")
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    @allure.title("Открываем страницу приложения")
    def open(self) -> None:
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/"
                        "slow-calculator.html")

    @allure.title("Нахлдим элемент delay очищаем его и заполняем новыми данными")
    def set_delay(self, delay: int) -> None:
        """Находит елемент, очищает его и вводит заданный параметр"""

        delay_input = self.driver.find_element(By.ID, "delay")

        delay_input.clear()

        delay_input.send_keys(delay)

    @allure.title("Находим элемент кнопка и кликамя")
    def click_button(self, button) -> None:
        """Кликает по кнопке"""
        self.driver.find_element(
            By.XPATH, f"//span[text()='{button}']").click()

    @allure.title("Находим элементы кнопок и кликамя")
    def click_buttons(self, buttons) -> None:
        """Нажимает на сочетания клавиш"""
        for button in buttons:
            self.click_button(button)

    @allure.title("Устанавливаем вемя ожидания до появления резульата в окне экрана")
    def wait_for_result(self, expected_result, delay: int) -> None:
        """Устанавливает явное ожидание появления результата вычисления"""
        # Добавляем +1 секунду к задержке для надежности
        WebDriverWait(self.driver, delay + 1).until(
            EC.text_to_be_present_in_element((
                By.CLASS_NAME, "screen"), expected_result)
        )

    @allure.title("Полуаем и сравниваем резульат")
    def get_result(self) -> str:
        """Получает текста элемента экран"""
        return self.driver.find_element(By.CLASS_NAME, "screen").text

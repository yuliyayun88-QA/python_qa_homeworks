from pages.calculator_page import CalculatorPage
from selenium import webdriver
import pytest
import allure


@pytest.fixture(scope="session")
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера
    """
    driver = webdriver.Firefox()
    driver.maximize_window()

    yield driver
    driver.quit()


@allure.feature("Калькулятор")
@allure.title("Тестирование калькулятора")
@allure.description("Тест проверяет работу приложения при вводе заданных "
                    "параметров")
@allure.severity(allure.severity_level.CRITICAL)
def test_calc(driver):
    """Тест проверяет корректную работу калькулятора при вводе заданных данных.
       :param driver: WebDriver - объект драйвера, переданный фикстурой
    """
    page = CalculatorPage(driver)

    with allure.step("Открытие страницы калькулятора"):
        page.open()

    with allure.step("Установка задержки 45 секунд"):
        page.enter_delay("45")

    with allure.step("Нажатие кнопок с соответствующими значениями"):
        for button in ["7", "+", "8", "="]:
            page.click_button(button)

    with allure.step("Ожидание результата 15"):
        page.wait_for_result("15")

    with allure.step("Проверка результата"):
        assert page.get_screen_text(
        ) == "15", f"Ожидали 15, а увидели: {page.get_screen_text()}"

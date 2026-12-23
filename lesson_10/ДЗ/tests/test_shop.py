import faker
from pages.shop_page import ShopPage
from selenium import webdriver
import pytest
import allure


@pytest.fixture(scope="session")
def driver():
    """Фикстура для инициализации и завершения работы драйвера
    """
    driver = webdriver.Firefox()
    driver.maximize_window()

    yield driver
    driver.quit()


@allure.title("Тестирование магазина")
@allure.description("Тест проверяет добавление товара в корзину "
                    "и вывод общей суммы")
@allure.feature("Магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop(driver):
    """Тест проверяет работу сайта Магазин.
       :param driver: WebDriver — объект драйвера, переданный фикстурой
    """
    page = ShopPage(driver)

    """при помощи библиотеки Faker задаем постоянно меняющиеся
    данные для регистрации.
       :param first_name: str — имя для регистрации
       :param last_name: str — фамилия для регистрации
       :param number: str — число для регистрации
    """
    fake = faker.Faker()
    first_name = fake.first_name()
    last_name = fake.last_name()
    number = fake.numerify("######")

    with allure.step("Открытие страницы для заполнения формы регистрации"):
        """Открываем сайт магазина в Firefox
        """
        page.open()

    with allure.step("Авторизация прользователя"):
        """Авторизуемся как пользователь standard_user
        """
        page.login("standard_user", "secret_sauce")

    with allure.step("Добавление товаров в корзину"):
        """Добавляем в корзину товары
        """
        page.add_to_cart("sauce-labs-backpack")
        page.add_to_cart("sauce-labs-bolt-t-shirt")
        page.add_to_cart("sauce-labs-onesie")

    with allure.step("Проверка наличия в корзине товара"):
        # Проверяем, что в корзине есть товар
        assert page.get_cart_count() == "3", (
          "Ярлыка с количеством на корзине не появилось или он не совпадает")

    with allure.step("Открытие страницы - Корзина"):
        """Переходим в корзину
        """
        page.open_cart()

    with allure.step("Нажатие кнопки Checkout"):
        page.click_checkout()

    with allure.step("Заполнение формы создания заказа"):
        """Заполняем форму и нажимаем Continue
        """
        page.fill_form(first_name, last_name, number)

    with allure.step("Получение итоговой цены"):
        """Ждём итоговую страницу и проверяем итоговую сумму
        """
        total_price = page.get_total_price()

    with allure.step("Проверка итоговой цены"):
        assert total_price == "Total: $58.29", (
            f"Ошибка: ожидалось 'Total: $58.29', но получено '{total_price}'")

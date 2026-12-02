import faker
from pages.shop_page import ShopPage


def test_shop(driver):
    page = ShopPage(driver)

    fake = faker.Faker()
    first_name = fake.first_name()
    last_name = fake.last_name()
    number = fake.numerify("######")

    # 1. Открываем сайт магазина в Firefox
    page.open()

    # 2. Авторизуемся как пользователь standard_user
    page.login("standard_user", "secret_sauce")

    # 3. Добавляем в корзину товары
    page.add_to_cart("sauce-labs-backpack")
    page.add_to_cart("sauce-labs-bolt-t-shirt")
    page.add_to_cart("sauce-labs-onesie")

    # Проверяем, что в корзине есть товар
    assert page.get_cart_count() == "3", (
        "Ярлыка с количеством на корзине не появилось или он не совпадает")

    # 4. Переходим в корзину
    page.open_cart()

    # 5. Нажимаем Checkout
    page.click_checkout()

    # 6-7. Заполняем форму и нажимаем Continue
    page.fill_form(first_name, last_name, number)

    # 8-10. Ждём итоговую страницу и проверяем сумму
    total_price = page.get_total_price()
    assert total_price == "Total: $58.29", (
        f"Ошибка: ожидалось 'Total: $58.29', но получено '{total_price}'")

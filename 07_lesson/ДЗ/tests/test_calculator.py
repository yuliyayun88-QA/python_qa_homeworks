from pages.calculator_page import CalculatorPage


def test_calc(driver):
    page = CalculatorPage(driver)

    page.open()
    page.enter_delay("45")

    for button in ["7", "+", "8", "="]:
        page.click_button(button)

    page.wait_for_result("15")
    assert page.get_screen_text(
    ) == "15", f"Ожидали 15, а увидели: {page.get_screen_text()}"

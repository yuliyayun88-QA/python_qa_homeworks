import pytest
from selenium import webdriver
from pages.google_page import GooglePage

@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get("https://www.google.com/")
    yield driver
    driver.quit()

def test_google_search(driver):
    search = GooglePage(driver)
    search.search_for("Selenium Python")
    results = search.get_search_results()

    assert len(results) > 0, "Результаты поиска не найдены."

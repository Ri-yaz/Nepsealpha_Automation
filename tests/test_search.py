from pages.home_page import HomePage


def test_stock_search_accepts_symbol(driver):
    home_page = HomePage(driver)
    home_page.load_homepage()
    home_page.enter_stock_symbol("NABIL")

    assert home_page.wait_for_stock_symbol("NABIL")

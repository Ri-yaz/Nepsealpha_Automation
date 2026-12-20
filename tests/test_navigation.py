from pages.home_page import HomePage


def test_hover_entire_navigation_bar(driver):
    home_page = HomePage(driver)
    home_page.load_homepage()
    home_page.show_mouse_pointer()
    home_page.hover_all_navigation_items()
    home_page.click_second_trading_signals_dropdown_item()

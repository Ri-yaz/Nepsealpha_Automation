
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains

class HomePage(BasePage):
    VERIFICATION_TEXT = (
        By.XPATH,
        "//*[contains(translate(text(), "
        "'ABCDEFGHIJKLMNOPQRSTUVWXYZ', "
        "'abcdefghijklmnopqrstuvwxyz'), "
        "'verify you are human')]"
    )

    def is_verification_displayed(self):
        elements = self.driver.find_elements(
            *self.VERIFICATION_TEXT
        )

        return any(element.is_displayed() for element in elements)


    URL = "https://nepsealpha.com/"

    SASTOSHARE_LOGO = (
        By.XPATH,
        "//img[@alt='Sastoshare Logo']"
    )

    ANDROID_APP = (
        By.XPATH,
        "//img[@alt='Android App']"
    )

    TRADING_VIEW = (
        By.XPATH,
        "//img[@alt='Trading View']"
    )

    ALPHA_TWITS = (
        By.XPATH,
        "//img[@alt='Alpha Twits']"
    )

    TOPBAR_LINKS = (
        ("Sastoshare Logo", SASTOSHARE_LOGO),
        ("Android App", ANDROID_APP),
        ("Trading View", TRADING_VIEW),
        ("Alpha Twits", ALPHA_TWITS),
    )

    def load_homepage(self):

        self.open_url(self.URL)

        self.wait_for_page_load()

        # Wait for the actual homepage logo
        logo = self.wait.until(
            EC.visibility_of_element_located(
                self.SASTOSHARE_LOGO
            )
        )

    def get_image_link(self, locator):
        image = self.find_element(locator)

        link = image.find_element(
            By.XPATH, "./ancestor::a[1]"
        )
        return link.get_attribute("href")

    def get_topbar_link_targets(self):
        """Return the names and destination URLs for topbar links."""
        return [
            (name, self.get_image_link(locator))
            for name, locator in self.TOPBAR_LINKS
        ]

    def is_image_loaded(self, locator):
        element = self.find_element(locator)

        return self.driver.execute_script(
            """
            return arguments[0].complete &&
                   arguments[0].naturalWidth > 0;
            """,
            element
        )
    # Top Bar Search Locators

    STOCK_SEARCH_INPUT = (
    By.XPATH, "//input[@id='__stock_symbol_search']"
)

    SEARCH_BUTTON = (
    By.XPATH, "//button[@id='searchBtn']"
)
    def enter_stock_symbol(self, stock_symbol):
        search_input = self.find_element(self.STOCK_SEARCH_INPUT)
        search_input.clear()
        search_input.send_keys(stock_symbol)

    def wait_for_stock_symbol(self, stock_symbol):
        """Wait until the search field contains the requested symbol."""
        return self.wait.until(
            lambda driver: driver.find_element(
                *self.STOCK_SEARCH_INPUT
            ).get_attribute("value") == stock_symbol
        )

    # Wait for NABIL autocomplete suggestion
    # Click NABIL suggestion

    def click_search_button(self):
        self.click_element(self.SEARCH_BUTTON)

    def get_search_input_value(self):
        return self.find_element(
        self.STOCK_SEARCH_INPUT
    ).get_attribute("value")


# Navigation Menu Locators

    MEDIA = (
    By.XPATH,
    "//ul[contains(@class,'sf-menu')]//a[normalize-space()='Media']"
)

    TRADING_SIGNALS = (
    By.XPATH,
    "//ul[contains(@class,'sf-menu')]//a[contains(@title,'Trading Signals')][normalize-space()='Trading Signals']"
)

    ALPHA_SCREEN = (
    By.XPATH,
    "//ul[contains(@class,'sf-menu')]//a[contains(@title,'Alpha Screen')][normalize-space()='Alpha Screen']"
)

    INVESTMENT_CALENDAR = (
    By.XPATH,
    "//ul[contains(@class,'sf-menu')]//a[contains(@title,'Investment Calendar')][normalize-space()='Investment Calendar']"
)

    ALPHA_CHARTS = (
    By.XPATH,
    "//ul[contains(@class,'sf-menu')]//a[contains(@title,'Alpha Charts')][normalize-space()='Alpha Charts']"
)

    TOOLS = (
    By.XPATH,
    "//ul[contains(@class,'sf-menu')]//a[contains(@title,'Tools')][normalize-space()='Tools']"
)

    EDUCATION = (
    By.XPATH,
    "//ul[contains(@class,'sf-menu')]//a[contains(@title,'Education')][normalize-space()='Education']"
)

    PREMIUM = (
    By.XPATH,
    "//ul[@class='sf-menu']//a[@title='Sasto Share'][normalize-space()='Premium']"
)

    NAVIGATION_ITEMS = (
        ("Media", MEDIA),
        ("Trading Signals", TRADING_SIGNALS),
        ("Alpha Screen", ALPHA_SCREEN),
        ("Investment Calendar", INVESTMENT_CALENDAR),
        ("Alpha Charts", ALPHA_CHARTS),
        ("Tools", TOOLS),
        ("Education", EDUCATION),
        ("Premium", PREMIUM),
    )

    def hover_navigation_item(self, locator):

        if isinstance(locator, tuple):
            element = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
        else:
            element = locator

        self.driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        element
    )

        ActionChains(self.driver).move_to_element(element).pause(2).perform()

        return element

    def hover_all_navigation_items(self):
        """Hover each visible item in the homepage navigation bar."""
        for name, locator in self.NAVIGATION_ITEMS:
            elements = self.driver.find_elements(*locator)
            element = next(
                (
                    item for item in elements
                    if item.is_displayed()
                    and item.size["width"] > 0
                    and item.size["height"] > 0
                ),
                None,
            )
            if element is not None:
                self.hover_navigation_item(element)

    def click_second_trading_signals_dropdown_item(self):
        """Open the second link under Trading Signals."""
        self.hover_navigation_item(self.TRADING_SIGNALS)
        dropdown_locator = (
            By.XPATH,
            f"({self.TRADING_SIGNALS[1]}/ancestor::li[1]/ul/li)[2]//a",
        )
        self.wait.until(
            EC.element_to_be_clickable(dropdown_locator)
        ).click()

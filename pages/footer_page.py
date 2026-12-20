
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class FooterPage(BasePage):

    FOOTER = (By.TAG_NAME, "footer")
    FOOTER_LINKS = (By.CSS_SELECTOR, "footer a")
    FACEBOOK_LINK = (By.XPATH, "//a[@title='Nepse Alpha Facebook Page']")
    TWITTER_LINK = (
        By.XPATH,
        "//a[@title='Nepse Alpha Twitter Page']",
    )
    EMAIL_LINK = (
        By.XPATH,
        "//a[@title='Mail']",
    )
    YOUTUBE_LINK = (
        By.XPATH,
        "//a[@title='Nepse Alpha Youtube Channel']",
    )

    def is_footer_visible(self):
        return self.wait.until(
        EC.visibility_of_element_located(self.FOOTER)
    ).is_displayed()

    def scroll_to_footer(self):
        self.driver.execute_script(
            "window.scrollTo({top: document.documentElement.scrollHeight, "
            "behavior: 'smooth'});"
        )
    def scroll_up_slightly(self, pixels=300):
        self.driver.execute_script(
            "window.scrollBy({top: -arguments[0], behavior: 'smooth'});",
            pixels,
        )

    def hover_facebook_link(self):
        self.hover_element(self.FACEBOOK_LINK)

    def click_facebook_link(self):
        self.click_element(self.FACEBOOK_LINK)

    def hover_twitter_link(self):
        self.hover_element(self.TWITTER_LINK)

    def click_twitter_link(self):
        self.click_element(self.TWITTER_LINK)

    def hover_email_link(self):
        self.hover_element(self.EMAIL_LINK)

    def click_email_link(self):
        self.click_element(self.EMAIL_LINK)

    def hover_youtube_link(self):
        self.hover_element(self.YOUTUBE_LINK)

    def click_youtube_link(self):
        self.click_element(self.YOUTUBE_LINK)

  


import time
from pages.footer_page import FooterPage


def test_footer_social_links_hover_and_click(driver):

    footer_page = FooterPage(driver)

    # Open homepage
    footer_page.open_url("https://nepsealpha.com/")
    footer_page.wait_for_page_load()

    time.sleep(3)

    # Show mouse marker
    footer_page.show_mouse_pointer()
    time.sleep(2)

    # Scroll to footer
    footer_page.scroll_to_footer()
    time.sleep(2)
    footer_page.scroll_up_slightly(pixels=500)
    footer_page.hover_facebook_link()
    footer_page.click_facebook_link()
    footer_page.hover_twitter_link()
    footer_page.click_twitter_link()
    footer_page.hover_email_link()
    footer_page.click_email_link()
    footer_page.hover_youtube_link()
    footer_page.click_youtube_link()



import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.page_load_strategy = "normal"

    # Enable Chrome browser and network logs
    options.set_capability(
        "goog:loggingPrefs",
        {
            "browser": "ALL",
            "performance": "ALL"
        }
    )

    browser = webdriver.Chrome(options=options)

    yield browser
    time.sleep(3)  # Optional: Wait for a moment before quitting


    browser.quit()


from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def open_url(self, url):
        self.driver.get(url)

    def wait_for_page_load(self):
        self.wait.until(
            lambda driver: driver.execute_script(
                "return document.readyState"
            ) == "complete"
        )

    def find_element(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def click_element(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def get_text(self, locator):
        return self.find_element(locator).text

    def is_visible(self, locator):
        try:
            return self.find_element(locator).is_displayed()
        except Exception:
            return False

    def scroll_to_element(self, locator):
        element = self.find_element(locator)

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

    def hover_element(self, locator):
        """Scroll an element into view and move the pointer over its center."""
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        ActionChains(self.driver).move_to_element(element).pause(1).perform()

    def get_page_title(self):
        return self.driver.title

    def show_mouse_pointer(self):
        self.driver.execute_script("""
        if (document.getElementById('selenium-visible-cursor')) return;

        const cursor = document.createElement('div');
        cursor.id = 'selenium-visible-cursor';

        Object.assign(cursor.style, {
            position: 'fixed',
            width: '18px',
            height: '18px',
            background: 'red',
            border: '2px solid white',
            borderRadius: '50%',
            zIndex: '999999',
            pointerEvents: 'none',
            left: '0px',
            top: '0px',
            transform: 'translate(-50%, -50%)',
            boxShadow: '0 0 5px black'
        });

        document.body.appendChild(cursor);

        document.addEventListener('mousemove', function(event) {
            window.__lastMouseX = event.clientX;
            window.__lastMouseY = event.clientY;
            cursor.style.left = event.clientX + 'px';
            cursor.style.top = event.clientY + 'px';
        });

        function updateScrollMarker() {
            const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
            const scrollProgress = maxScroll > 0 ? window.scrollY / maxScroll : 0;
            const markerTravel = Math.max(0, window.innerHeight - cursor.offsetHeight);

            cursor.style.left = (window.innerWidth - cursor.offsetWidth / 2) + 'px';
            cursor.style.top = (scrollProgress * markerTravel + cursor.offsetHeight / 2) + 'px';
        }

        window.addEventListener('scroll', updateScrollMarker, {passive: true});
        window.addEventListener('resize', updateScrollMarker);
        updateScrollMarker();
    """)

    

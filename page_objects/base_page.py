from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

class BasePage:
    """
    BasePage class that all page objects will inherit from.
    Contains common methods for interacting with web elements.
    """
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    def find_element(self, locator):
        """Waits for an element to be visible and returns it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def do_click(self, locator):
        """Waits for an element to be clickable and then clicks it using JavaScript."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def do_send_keys(self, locator, text):
        """Waits for an element to be visible and sends text to it."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_element_text(self, locator):
        """Waits for an element to be visible and returns its text."""
        element = self.find_element(locator)
        return element.text

    def is_visible(self, locator):
        """Checks if an element is visible on the page."""
        try:
            element = self.find_element(locator)
            return element.is_displayed()
        except:
            return False

    def get_title(self, title):
        """Waits for the page title to match the expected title."""
        self.wait.until(EC.title_is(title))
        return self.driver.title
import pytest
from page_objects.home_page import HomePage
from utils.config_reader import get_config
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures("driver")
class TestNavigation:

    def test_about_us_link_redirects_to_coming_soon(self):
        """
        Tests if clicking 'About Us' in the footer navigates to the 'Coming Soon' page.
        """
        self.driver.get(get_config("test_data", "base_url"))
        home_page = HomePage(self.driver)

        home_page.click_about_us()

        assert home_page.is_coming_soon_page_visible(), "'Coming Soon!' page did not load."
        assert "coming-soon" in self.driver.current_url, "URL is not the expected 'coming-soon' URL."
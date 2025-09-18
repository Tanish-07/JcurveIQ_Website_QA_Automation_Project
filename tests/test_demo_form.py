import pytest
from page_objects.home_page import HomePage
from utils.config_reader import get_config


@pytest.mark.usefixtures("driver")
class TestDemoForm:

    def test_select_from_assets_dropdown(self):
        """
        Tests the functionality of the 'Assets Under Management' dropdown.
        """
        self.driver.get(get_config("test_data", "base_url"))
        home_page = HomePage(self.driver)

        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        option_to_select = "$100M - $1B"
        home_page.select_assets_under_management(option_to_select)

        pass
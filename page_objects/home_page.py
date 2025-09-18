from selenium.webdriver.common.by import By
from page_objects.base_page import BasePage


class HomePage(BasePage):
    """Page Object for the JcurveIQ Homepage"""

    # --- Locators (Updated with your HTML) ---
    ABOUT_US_LINK = (By.LINK_TEXT, "About Us")
    PRIVACY_POLICY_LINK = (By.LINK_TEXT, "Privacy Policy")
    COMING_SOON_HEADER = (By.XPATH, "//h1[text()='Coming Soon!']")

    # Demo Form Locators
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Email Address *']")
    COMPANY_INPUT = (By.XPATH, "//input[@placeholder='Company/Fund Name *']")
    ROLE_INPUT = (By.XPATH, "//input[@placeholder='Your Role/Title *']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='Phone Number']")
    ASSETS_DROPDOWN_BUTTON = (By.XPATH, "//button[span[text()='Assets Under Management']]")
    SCHEDULE_DEMO_BUTTON = (By.XPATH, "//button[contains(., 'Schedule Demo')]")

    def __init__(self, driver):
        super().__init__(driver)

    # --- Page Actions ---
    def click_about_us(self):
        """Clicks the 'About Us' link in the footer."""
        self.do_click(self.ABOUT_US_LINK)

    def click_privacy_policy(self):
        """Clicks the 'Privacy Policy' link in the footer."""
        self.do_click(self.PRIVACY_POLICY_LINK)

    def is_coming_soon_page_visible(self):
        """Checks if the 'Coming Soon!' header is visible."""
        return self.is_visible(self.COMING_SOON_HEADER)

    def select_assets_under_management(self, option_text):
        """
        Handles the custom dropdown.
        1. Clicks the main button to open the options.
        2. Clicks the option based on the visible text.
        """
        self.do_click(self.ASSETS_DROPDOWN_BUTTON)
        # The options are in <option> tags. We create a dynamic locator for the option.
        option_locator = (By.XPATH, f"//option[contains(., '{option_text}')]")
        self.do_click(option_locator)

    def click_schedule_demo(self):
        """Clicks the 'Schedule Demo' button."""
        self.do_click(self.SCHEDULE_DEMO_BUTTON)

    def is_email_input_invalid(self):
        """
        Checks for the 'aria-invalid' attribute on the email input field.
        This is a modern and reliable way to check for validation errors.
        """
        element = self.find_element(self.EMAIL_INPUT)
        return element.get_attribute("aria-invalid") == "true"
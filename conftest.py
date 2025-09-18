import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager

def pytest_addoption(parser):
    """Adds a command-line option to specify the browser."""
    parser.addoption("--browser", action="store", default="chrome", help="Specify browser: chrome or firefox")

@pytest.fixture(scope="class")
def driver(request):
    """
    WebDriver fixture that sets up and tears down the browser.
    Initializes the driver based on the --browser command-line argument.
    """
    browser_name = request.config.getoption("browser")
    driver = None
    if browser_name.lower() == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    elif browser_name.lower() == "firefox":
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=options)
    else:
        raise pytest.UsageError(f"--browser option is invalid: {browser_name}")

    driver.implicitly_wait(10) # Global implicit wait
    request.cls.driver = driver # Attach the driver to the test class
    yield driver
    # Teardown: quit the driver after tests are done
    driver.quit()
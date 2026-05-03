import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="module")
def driver():
    """
    Sets up headless Chrome driver.
    Uses webdriver-manager to auto-download the correct ChromeDriver.
    """
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


class TestUISmokeTests:
    """
    UI smoke tests for https://the-internet.herokuapp.com
    A public test site safe for automation demos.
    Demonstrates: Selenium WebDriver, explicit waits, locators.
    """

    @pytest.mark.ui
    @pytest.mark.smoke
    def test_page_title_loads(self, driver):
        """Home page should load with a valid title"""
        driver.get("https://the-internet.herokuapp.com")
        assert "The Internet" in driver.title

    @pytest.mark.ui
    @pytest.mark.smoke
    def test_login_page_accessible(self, driver):
        """Login page should be accessible and display form"""
        driver.get("https://the-internet.herokuapp.com/login")
        wait = WebDriverWait(driver, 10)
        username = wait.until(EC.presence_of_element_located((By.ID, "username")))
        password = driver.find_element(By.ID, "password")
        assert username.is_displayed()
        assert password.is_displayed()

    @pytest.mark.ui
    @pytest.mark.smoke
    def test_successful_login(self, driver):
        """Valid credentials should result in successful login"""
        driver.get("https://the-internet.herokuapp.com/login")
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        wait = WebDriverWait(driver, 10)
        flash = wait.until(EC.presence_of_element_located((By.ID, "flash")))
        assert "You logged into a secure area!" in flash.text

    @pytest.mark.ui
    @pytest.mark.smoke
    def test_failed_login_shows_error(self, driver):
        """Invalid credentials should show an error message"""
        driver.get("https://the-internet.herokuapp.com/login")
        driver.find_element(By.ID, "username").send_keys("wrong_user")
        driver.find_element(By.ID, "password").send_keys("wrong_pass")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        wait = WebDriverWait(driver, 10)
        flash = wait.until(EC.presence_of_element_located((By.ID, "flash")))
        assert "Your username is invalid!" in flash.text

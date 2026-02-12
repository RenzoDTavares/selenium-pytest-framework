from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from config import Config
from utils.logger import get_logger

class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.logger = get_logger(self.__class__.__name__)

    def find_element(self, locator: tuple, timeout: int = None) -> WebElement:
        t = timeout if timeout else Config.TIMEOUT
        try:
            return WebDriverWait(self.driver, t).until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            self.logger.error(f"TIMEOUT: Element {locator} not found after {t}s.")
            raise

    def click(self, locator: tuple) -> None:
        self.logger.info(f"Clicking element: {locator}")
        try:
            element = WebDriverWait(self.driver, Config.TIMEOUT).until(EC.element_to_be_clickable(locator))
            element.click()
        except TimeoutException:
            self.logger.error(f"CLICK ERROR: Element {locator} is not clickable.")
            raise

    def write(self, locator: tuple, text: str) -> None:
        self.logger.info(f"Writing '{text}' into: {locator}")
        try:
            element = self.find_element(locator)
            element.clear()
            element.send_keys(text)
        except Exception as e:
            self.logger.error(f"WRITE ERROR: {str(e)}")
            raise

    def get_text(self, locator: tuple) -> str:
        try:
            text = self.find_element(locator).text
            self.logger.info(f"Captured text: '{text}' from {locator}")
            return text
        except Exception as e:
            self.logger.error(f"READ ERROR: {str(e)}")
            raise
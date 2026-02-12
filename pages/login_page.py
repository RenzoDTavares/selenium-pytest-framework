from pages.base_page import BasePage
from pages.locators import LoginLocators
from config import Config

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Dynamically construct the URL
        self.url = f"{Config.BASE_URL}/index.php?rt=account/login"

    def open_page(self):
        self.logger.info(f"Opening page: {self.url}")
        self.driver.get(self.url)
        return self

    def login_with_credentials(self, username, password):
        self.write(LoginLocators.USERNAME_INPUT, username)
        self.write(LoginLocators.PASSWORD_INPUT, password)
        self.click(LoginLocators.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(LoginLocators.ERROR_MESSAGE)
from selenium.webdriver.common.by import By

class LoginLocators:
    USERNAME_INPUT = (By.ID, "loginFrm_loginname")
    PASSWORD_INPUT = (By.ID, "loginFrm_password")
    LOGIN_BUTTON = (By.XPATH, "//button[@title='Login']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".alert.alert-error.alert-danger") 
import pytest
from pages.login_page import LoginPage

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.mark.regression
def test_login_failure_invalid_credentials(login_page):
    login_page.open_page()
    login_page.login_with_credentials("invalid_user", "wrong_password")
    
    error_message = login_page.get_error_message()
    
    assert "Error: Incorrect login or password provided." in error_message
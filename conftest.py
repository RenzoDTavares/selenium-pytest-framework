import pytest
import os
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from config import Config

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call':
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            driver = item.funcargs.get('driver')
            if driver:
                timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
                file_name = f"{item.name}_{timestamp}.png"
                
                screenshot_dir = os.path.join(os.getcwd(), "reports", "screenshots")
                if not os.path.exists(screenshot_dir):
                    os.makedirs(screenshot_dir)
                
                save_path = os.path.join(screenshot_dir, file_name)
                driver.save_screenshot(save_path)
                
                html_path = f"screenshots/{file_name}"
                
                if pytest_html:
                    extra.append(pytest_html.extras.image(html_path))
        
        if os.path.exists(Config.LOG_FILE):
            try:
                with open(Config.LOG_FILE, "r", encoding="utf-8") as f:
                    log_content = f.read()
                
                found_log_section = False
                for i, section in enumerate(report.sections):
                    if section[0] == 'Captured log':
                        report.sections[i] = ('Captured log', log_content)
                        found_log_section = True
                        break
                
                if not found_log_section:
                    report.sections.append(('Captured log', log_content))
                    
            except Exception as e:
                print(f"Erro ao injetar log: {e}")

        report.extra = extra

@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    
    if not browser:
        browser = Config.BROWSER
    
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless or Config.HEADLESS:
            options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        
        driver_service = ChromeService(ChromeDriverManager().install())
        _driver = webdriver.Chrome(service=driver_service, options=options)
        
    elif browser == "firefox":
        driver_service = FirefoxService(GeckoDriverManager().install())
        _driver = webdriver.Firefox(service=driver_service)
        
    else:
        raise ValueError(f"Browser '{browser}' is not supported.")

    _driver.maximize_window()
    yield _driver
    _driver.quit()

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", help="Browser to run tests: chrome or firefox")
    parser.addoption("--headless", action="store_true", help="Run in headless mode")
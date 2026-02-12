import os

class Config:
    BASE_URL = "https://automationteststore.com"
    LOG_FILE = os.path.join(os.getcwd(), "logs", "automation.log")
    TIMEOUT = 10
    BROWSER = "chrome" 
    HEADLESS = False    
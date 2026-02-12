# 🚀 Selenium Pytest Framework

A robust, scalable, and modular Test Automation Framework built with **Python**, **Selenium WebDriver**, and **Pytest**. Designed for high-performance UI testing with detailed reporting and CI/CD integration.

## 🏗️ Architecture

This project follows the **Page Object Model (POM)** design pattern to ensure code maintainability and reusability.

* **Tests:** Pytest for test execution and assertions.
* **Driver Management:** `webdriver-manager` for automatic driver binaries handling.
* **Reporting:** Pytest-HTML for rich HTML reports with embedded screenshots on failure.
* **Logging:** Custom logging utility with distinct log files per execution.
* **CI/CD:** Integrated with GitHub Actions for automated regression testing.

## 🛠️ Tech Stack

* [Python 3.10+](https://www.python.org/)
* [Selenium WebDriver](https://www.selenium.dev/)
* [Pytest](https://docs.pytest.org/)
* [Pytest-HTML](https://pypi.org/project/pytest-html/)

## ⚙️ Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/RenzoDTavares/selenium-pytest-framework.git
    cd selenium-pytest-framework
    ```

2.  **Create a Virtual Environment (Recommended):**
    ```bash
    python -m venv venv
    # Windows:
    venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## 🧪 Running Tests

### Default Execution (Chrome)
Runs all tests in Chrome browser with UI.
```bash
pytest

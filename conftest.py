import pytest
import allure
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    """Создание экземпляра ChromeDriver перед каждым тестом."""
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # закомментировано, чтобы видеть браузер
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Укажи явный путь к chromedriver, если нужно
    service = Service()  # или Service("/path/to/chromedriver")
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()

    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Скриншот при падении теста."""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            try:
                if driver.session_id:
                    os.makedirs("screenshots", exist_ok=True)
                    screenshot_path = f"screenshots/{item.name}.png"
                    driver.save_screenshot(screenshot_path)
                    allure.attach.file(
                        screenshot_path,
                        name=f"Screenshot - {item.name}",
                        attachment_type=allure.attachment_type.PNG,
                    )
            except Exception as e:
                print(f"⚠️ Не удалось сохранить скриншот: {e}")

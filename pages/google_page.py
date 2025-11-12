# pages/google_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class GooglePage:
    SEARCH_BOX = (By.NAME, "q")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get("https://www.google.com")

    def search(self, text):
        box = self.wait.until(EC.presence_of_element_located(self.SEARCH_BOX))
        box.send_keys(text)
        box.submit()
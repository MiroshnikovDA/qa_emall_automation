import os
import time
import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class CategoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.product_selector = "div.catalog-item__content"
        self.cookie_button = "button.cookie-btn"
        self.modal_close = "button.modal-close, div.popup__close"

    def open_category(self, url):
        self.driver.get(url)
        time.sleep(2)  # первичная загрузка JS
        self.close_popups()
        # ждем появления хотя бы одной карточки товара
        try:
            WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, self.product_selector))
            )
        except Exception:
            print("⚠️ Товары не появились за время ожидания")

    def close_popups(self):
        try:
            cookie_button = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, self.cookie_button))
            )
            cookie_button.click()
            time.sleep(1)
        except Exception:
            pass

        modals = self.driver.find_elements(By.CSS_SELECTOR, self.modal_close)
        for m in modals:
            try:
                m.click()
                time.sleep(0.5)
            except Exception:
                pass

    def scroll_to_bottom(self, timeout=60):
        start = time.time()
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        while time.time() - start < timeout:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

    def count_visible_products(self):
        try:
            products = WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, self.product_selector))
            )
            visible = [el for el in products if el.is_displayed()]
            return visible
        except Exception:
            return []

    def save_screenshot(self, name):
        os.makedirs("screenshots", exist_ok=True)
        safe_name = re.sub(r'[^a-zA-Z0-9_-]', '_', name)
        path = f"screenshots/{safe_name}.png"
        try:
            self.driver.save_screenshot(path)
            allure.attach.file(
                path,
                name=safe_name,
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"⚠️ Не удалось сохранить скриншот: {e}")
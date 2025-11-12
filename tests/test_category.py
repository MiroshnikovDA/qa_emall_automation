import os
import time
import hashlib
import pytest
import allure
from selenium.webdriver.common.by import By

categories = {
    "Ноутбуки": "https://emall.by/category/4781",
    "Смартфоны": "https://emall.by/category/3751"
}

@pytest.mark.smoke
@pytest.mark.regression
@allure.title("Проверка отображения товаров в категориях (упрощённая версия)")
@pytest.mark.parametrize("category_name, url", categories.items())
def test_category_products_simple(driver, category_name, url):
    # --- Папка для скриншотов ---
    screenshots_dir = "screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)

    # --- Генерация безопасного имени файла ---
    safe_name = ''.join(c if c.isalnum() else '_' for c in category_name)
    url_hash = hashlib.md5(url.encode()).hexdigest()[:6]
    screenshot_path = os.path.join(screenshots_dir, f"{safe_name}_{url_hash}.png")

    # --- Открываем страницу категории ---
    driver.get(url)
    time.sleep(5)

    # --- Скроллим немного, чтобы подгрузились товары ---
    driver.execute_script("window.scrollTo(0, 1000);")
    time.sleep(3)

    # --- Находим карточки товаров ---
    products = driver.find_elements(By.CSS_SELECTOR, "div.card-image_container__ag0cA")

    # --- Делаем скриншот ---
    driver.save_screenshot(screenshot_path)
    allure.attach.file(screenshot_path, name=f"Screenshot_{safe_name}", attachment_type=allure.attachment_type.PNG)

    # --- Проверка ---
    print(f"Категория {category_name}: найдено {len(products)} товаров")
    assert len(products) > 0, f"⚠️ На странице категории '{category_name}' не найдено товаров!"
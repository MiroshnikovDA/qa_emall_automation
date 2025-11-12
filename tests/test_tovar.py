import time
import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

@allure.title("Проверка категории «Смартфоны» — видимость товаров")
@allure.description("Тест открывает категорию и проверяет, что товары загружаются на страницу")
@allure.label('owner', 'Dmitrij Mirosnikov')
@pytest.mark.smoke
@pytest.mark.regression
def test_category_smartphones(driver):
    driver.get("https://emall.by/category/3751")
    time.sleep(3)  # первичная загрузка

    # Закрываем куки-баннер
    try:
        cookie_btn = WebDriverWait(driver, 5).until(
            lambda d: d.find_element(By.CSS_SELECTOR, "button.cookie-btn")
        )
        cookie_btn.click()
        time.sleep(1)
    except Exception:
        pass

    # Селектор для всех карточек товара
    card_parent_selector = "div.products_container__ntvth.products_grid__9yjbu > div > div"

    timeout = 120
    poll = 2
    start = time.time()
    products_count = 0

    last_height = driver.execute_script("return document.body.scrollHeight")

    while time.time() - start < timeout:
        # Прокрутка вниз для подгрузки
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # Считаем видимые карточки
        products_count = driver.execute_script(
            f"return Array.from(document.querySelectorAll('{card_parent_selector}'))"
            ".filter(el => el.offsetParent !== null).length;"
        )

        if products_count > 0:
            break

        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    assert products_count > 0, f"На странице нет видимых товаров после {timeout} секунд ожидания"
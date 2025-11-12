import pytest
import allure
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@allure.title("Проверка главной страницы emall.by")
@allure.description("Тест проверяет загрузку главной страницы и отображение логотипа")
@allure.label('owner', 'Dmitrij Mirosnikov')
@pytest.mark.smoke
@pytest.mark.regression
def test_emall_main_page(driver):
    url = "https://emall.by"
    with allure.step(f"Открываем страницу {url}"):
        driver.get(url)
        time.sleep(2)

    with allure.step("Закрываем куки‑баннер, если появляется"):
        try:
            cookie_button = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button.cookie-btn"))
            )
            driver.execute_script("arguments[0].click();", cookie_button)
            time.sleep(1)
        except:
            pass

    with allure.step("Проверяем, что логотип видим"):
        # Пробуем несколько селекторов логотипа
        selectors = [
            'img[alt="EMALL"]',
            'img.logo',
            'header img'
        ]
        logo = None
        for sel in selectors:
            try:
                logo = WebDriverWait(driver, 20).until(
                    EC.visibility_of_element_located((By.CSS_SELECTOR, sel))
                )
                break
            except:
                continue

        assert logo is not None and logo.is_displayed(), \
               f"Логотип не найден ни по одному из селекторов: {selectors}"
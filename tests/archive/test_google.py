from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_emall_main_page(driver):
    driver.get("https://emall.by")

    # Закрываем куки-баннер, если появляется
    try:
        cookie_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.cookie-btn"))
        )
        cookie_button.click()
    except:
        pass

    # Ждем header, чтобы убедиться, что страница загрузилась
    header = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.TAG_NAME, "header"))
    )

    # Проверяем логотип внутри header
    logo = header.find_element(By.CSS_SELECTOR, "img")
    assert logo.is_displayed()
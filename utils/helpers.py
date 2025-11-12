import time
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def wait_for_element(driver, locator, timeout=10):
    """
    Универсальное ожидание появления элемента на странице.
    Возвращает найденный элемент или None.
    """
    try:
        element = WebDriverWait(driver, timeout).until(EC.presence_of_element_located(locator))
        return element
    except TimeoutException:
        print(f"[!] Элемент не найден: {locator}")
        return None


def click_if_present(driver, locator, timeout=5):
    """
    Кликает по элементу, если он есть и кликабелен.
    """
    try:
        element = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
        element.click()
        time.sleep(1)
        return True
    except Exception:
        return False


def safe_find_elements(driver, locator):
    """
    Возвращает список элементов или пустой список, если ничего не найдено.
    """
    try:
        return driver.find_elements(*locator)
    except NoSuchElementException:
        return []


def scroll_into_view(driver, element):
    """
    Прокручивает страницу к элементу.
    """
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    time.sleep(0.5)
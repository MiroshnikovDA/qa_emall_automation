from selenium.webdriver.common.by import By

class CategoryLocators:
    PRODUCT_CARDS = (By.CSS_SELECTOR, "div.products_container__ntvth div.card-image_container__ag0cA")
    LISTING_BODY = (By.CSS_SELECTOR, "div.listing_body__se0i7")
    COOKIE_BUTTON = (By.CSS_SELECTOR, "button.cookie-btn")
    MODAL_CLOSE = (By.CSS_SELECTOR, "button.modal-close, div.popup__close")
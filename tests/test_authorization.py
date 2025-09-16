from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from locators import MainPageLocators, LoginPageLocators


class TestAuthorization:
    def test_authorization_from_main_page(self, driver, registered_user):
        driver.get("https://stellarburgers.nomoreparties.site/")
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON_FORM).click()
        wait = WebDriverWait(driver, 10)
        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()

    def test_authorization_from_personal_account(self, driver, registered_user):
        driver.get("https://stellarburgers.nomoreparties.site/")
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON_FORM).click()
        wait = WebDriverWait(driver, 10)
        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()

    def test_authorization_from_registration_form(self, driver, registered_user):
        driver.get("https://stellarburgers.nomoreparties.site/")
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*LoginPageLocators.LOGIN_LINK).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON_FORM).click()
        wait = WebDriverWait(driver, 10)
        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()
        
    def test_authorization_from_password_recovery(self, driver, registered_user):
        driver.get("https://stellarburgers.nomoreparties.site/")
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.FORGOT_PASSWORD_LINK).click()
        driver.find_element(*LoginPageLocators.LOGIN_LINK).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON_FORM).click()
        wait = WebDriverWait(driver, 10)
        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from locators import MainPageLocators, LoginPageLocators, PersonalAccountLocators, ConstructorLocators
from data import generate_email, generate_password, generate_name


class TestNavigation:
    def test_go_to_personal_account(self, driver, registered_user):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait = WebDriverWait(driver, 15)        
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON_FORM).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()        
        logout_button = wait.until(EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON))
        assert logout_button.is_displayed()

    def test_go_from_account_to_constructor_via_constructor(self, driver, registered_user):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait = WebDriverWait(driver, 15)        
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON_FORM).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()        
        logout_button = wait.until(EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON))
        constructor_button = wait.until(EC.element_to_be_clickable(MainPageLocators.CONSTRUCTOR_BUTTON))
        constructor_button.click()
        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()

    def test_go_from_account_to_constructor_via_logo(self, driver, registered_user):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait = WebDriverWait(driver, 15)        
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON_FORM).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()        
        logout_button = wait.until(EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON))
        wait.until(EC.visibility_of_element_located(MainPageLocators.LOGO)).click()
        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()
        
    def test_logout_from_account(self, driver, registered_user):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait = WebDriverWait(driver, 15)        
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON_FORM).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()        
        logout_button = wait.until(EC.visibility_of_element_located(PersonalAccountLocators.LOGOUT_BUTTON)).click()
        login_button = wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON_FORM))
        assert login_button.is_displayed()
        



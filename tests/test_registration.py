from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegistrationPageLocators
from data import generate_email, generate_password, generate_name

class TestRegistration:
    def test_successful_registration(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*RegistrationPageLocators.REG_EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegistrationPageLocators.REG_PASSWORD_INPUT).send_keys(generate_password(6))
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()
        wait = WebDriverWait(driver, 15)
        assert wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON_FORM))



    def test_invalid_password(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*RegistrationPageLocators.REG_EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegistrationPageLocators.REG_PASSWORD_INPUT).send_keys("123")
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()
        wait = WebDriverWait(driver, 15)
        assert wait.until(EC.visibility_of_element_located(RegistrationPageLocators.PASSWORD_ERROR))    


    def test_empty_name_field(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegistrationPageLocators.REG_EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegistrationPageLocators.REG_PASSWORD_INPUT).send_keys(generate_password(6))
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()
        wait = WebDriverWait(driver, 15)        
        assert "register" in driver.current_url
        assert wait.until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTER_BUTTON))
        

    def test_invalid_email_format(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*RegistrationPageLocators.REG_EMAIL_INPUT).send_keys("invalid-email")
        driver.find_element(*RegistrationPageLocators.REG_PASSWORD_INPUT).send_keys(generate_password(6))
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()
        wait = WebDriverWait(driver, 15)
        assert "register" in driver.current_url
        assert wait.until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTER_BUTTON)) 

    def test_empty_email_field(self, driver):        
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*RegistrationPageLocators.REG_PASSWORD_INPUT).send_keys(generate_password(6))
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()
        wait = WebDriverWait(driver, 15)
        assert "register" in driver.current_url
        assert wait.until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTER_BUTTON)) 

    def test_empty_password_field(self, driver):        
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*RegistrationPageLocators.REG_EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()
        wait = WebDriverWait(driver, 15)
        assert "register" in driver.current_url
        assert wait.until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTER_BUTTON))         

    
    def test_existing_account_registration(self, driver, registered_user):
        driver.get("https://stellarburgers.nomoreparties.site/")
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(registered_user["name"])
        driver.find_element(*RegistrationPageLocators.REG_EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*RegistrationPageLocators.REG_PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()
        wait = WebDriverWait(driver, 15)        
        assert "register" in driver.current_url
        assert wait.until(EC.visibility_of_element_located(RegistrationPageLocators.REGISTER_BUTTON))
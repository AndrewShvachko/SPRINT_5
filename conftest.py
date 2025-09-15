import pytest
from selenium import webdriver
from locators import MainPageLocators, LoginPageLocators, RegistrationPageLocators
from data import generate_email, generate_password, generate_name


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.nomoreparties.site/")
    yield driver
    driver.quit()


@pytest.fixture
def registered_user(driver):
    email = generate_email()
    password = generate_password(6)
    name = generate_name()

    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

    driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*RegistrationPageLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

    return {"email": email, "password": password, "name": name}

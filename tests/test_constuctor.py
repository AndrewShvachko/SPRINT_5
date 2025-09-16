from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from locators import ConstructorLocators

class TestConstructor:
    def test_constructor_buns_section(self, driver):
        driver.get("https://stellarburgers.nomoreparties.site/")
        wait = WebDriverWait(driver, 10)
        driver.find_element(*ConstructorLocators.SAUCES_SECTION).click()
        wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_SECTION))
        driver.find_element(*ConstructorLocators.BUNS_SECTION).click()
        active_section = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_SECTION))
        assert "Булки" in active_section.text
        
    def test_constructor_sauces_section(self, driver):
        driver.get("https://stellarburgers.nomoreparties.site/")
        wait = WebDriverWait(driver, 10)
        driver.find_element(*ConstructorLocators.SAUCES_SECTION).click()
        active_section = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_SECTION))
        assert "Соусы" in active_section.text

    def test_constructor_fillings_section(self, driver):
        driver.get("https://stellarburgers.nomoreparties.site/")
        wait = WebDriverWait(driver, 10)
        driver.find_element(*ConstructorLocators.FILLINGS_SECTION).click()
        active_section = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_SECTION))
        assert "Начинки" in active_section.text        
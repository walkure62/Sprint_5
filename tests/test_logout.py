from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import LoginLocators
from locators import MainPageLocators
from locators import RegistrationLocators

class TestLogout:
    
    
    def test_logout_true(self, driver, registered_user):
        wait = WebDriverWait(driver, 10)
        
        driver.find_element(*MainPageLocators.login_and_registration_button).click()
        driver.find_element(*LoginLocators.email_input).send_keys(registered_user.get('email'))
        driver.find_element(*RegistrationLocators.password_input).send_keys(registered_user.get('password'))
        driver.find_element(*LoginLocators.entry_button).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Выйти"]'))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Вход и регистрация"]')))
        
        assert len(driver.find_elements(By.CLASS_NAME, 'circleSmall')) == 0 and len(driver.find_elements(By.XPATH, '//h3[@class="profileText name"]')) == 0 and len(driver.find_elements(By.XPATH, '//button[text()="Вход и регистрация"]')) == 1
        

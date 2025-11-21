from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import LoginLocators
from locators import MainPageLocators
from locators import RegistrationLocators


class TestRegistration:
    
    
    def test_registration_true(self, driver, test_user):
        password = test_user.get('password')
        wait = WebDriverWait(driver, 10)
        
        driver.find_element(*MainPageLocators.login_and_registration_button).click()
        wait.until(EC.element_to_be_clickable(LoginLocators.no_account_button)).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.email_input)).click()
        driver.find_element(*RegistrationLocators.email_input).send_keys(test_user.get('email'))
        driver.find_element(*RegistrationLocators.password_input).send_keys(password)
        driver.find_element(*RegistrationLocators.submit_password_input).send_keys(password)
        driver.find_element(*RegistrationLocators.create_account_button).click()
        wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, 'circleSmall'))
        )
        wait.until(
            EC.visibility_of_element_located((By.XPATH, '//h3[@class="profileText name"]'))
        )
        assert len(driver.find_elements(By.CLASS_NAME, 'circleSmall')) > 0 and 'User' in driver.find_element(By.XPATH, '//h3[@class="profileText name"]').text
        
        
    def test_registration_with_incorrect_email(self, driver):
        wait = WebDriverWait(driver, 10)
        
        driver.find_element(*MainPageLocators.login_and_registration_button).click()
        wait.until(EC.element_to_be_clickable(LoginLocators.no_account_button)).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.email_input)).click()
        driver.find_element(*RegistrationLocators.email_input).send_keys('incorrect_email.ru')
        driver.find_element(*RegistrationLocators.create_account_button).click()
        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "input_inputError__fLUP9")))
        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "input_span__yWPqB")))
        
        assert len(driver.find_elements(By.CLASS_NAME, "input_inputError__fLUP9")) == 3 and driver.find_element(By.CLASS_NAME, "input_span__yWPqB").text == 'Ошибка'
        
    def test_registration_existing_user(self, driver, registered_user):
        wait = WebDriverWait(driver, 10)
        
        driver.find_element(*MainPageLocators.login_and_registration_button).click()
        driver.find_element(*LoginLocators.no_account_button).click()
        wait.until(EC.element_to_be_clickable(RegistrationLocators.email_input)).click()
        driver.find_element(*RegistrationLocators.email_input).send_keys(registered_user.get('email'))
        driver.find_element(*RegistrationLocators.password_input).send_keys(registered_user.get('password'))
        driver.find_element(*RegistrationLocators.submit_password_input).send_keys(registered_user.get('password'))
        driver.find_element(*RegistrationLocators.create_account_button).click()
        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "input_inputError__fLUP9")))
        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "input_span__yWPqB")))
        
        assert len(driver.find_elements(By.CLASS_NAME, "input_inputError__fLUP9")) == 3 and driver.find_element(By.CLASS_NAME, "input_span__yWPqB").text == 'Ошибка'
        
        
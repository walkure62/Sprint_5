from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *
from const import Urls

class TestAddCard:
    
    
    def test_add_card_unathtorize_user(self, driver):
        wait = WebDriverWait(driver, 10)
        
        driver.find_element(*MainPageLocators.add_item_button).click()
        wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, 'homePage_modal__zSdUB'))
        )
        assert len(driver.find_elements(By.CLASS_NAME, 'homePage_modal__zSdUB')) > 0 and driver.find_element(By.XPATH, '//div[@class="homePage_modal__zSdUB"]//h1').text == 'Чтобы разместить объявление, авторизуйтесь'
        
    def test_add_card__existing_user(self, driver, registered_user, title, description, price):
        wait = WebDriverWait(driver, 10)
        title = title
        description = description
        price = price
        
        driver.find_element(*MainPageLocators.login_and_registration_button).click()
        driver.find_element(*LoginLocators.email_input).send_keys(registered_user.get('email'))
        driver.find_element(*RegistrationLocators.password_input).send_keys(registered_user.get('password'))
        driver.find_element(*LoginLocators.entry_button).click()
        
        wait.until(EC.invisibility_of_element_located((By.CLASS_NAME, 'homePage_modal__zSdUB')))
        wait.until(EC.element_to_be_clickable(MainPageLocators.add_item_button)).click()
        
        name_input = wait.until(EC.visibility_of_element_located(AddItemLocators.name_input))
        name_input.send_keys(title)
        
        description_textarea = driver.find_element(*AddItemLocators.description_textarea)
        description_textarea.send_keys(description)
        
        driver.find_element(*AddItemLocators.price_input).send_keys(price)
        driver.find_element(*AddItemLocators.category_dropdown_button_close).click()
        driver.find_elements(*AddItemLocators.category_dropdown_button_open)[1].click()
        driver.find_element(*AddItemLocators.city_dropdown_button_close).click()
        driver.find_elements(*AddItemLocators.city_dropdown_button_open)[2].click()
        driver.find_element(*AddItemLocators.publication_button).click()
        driver.get((Urls.USER_PROFILE_URL))
        
        wait.until(lambda d: len(driver.find_elements(*ProfileLocators.items_name)) > 0)
        
        list_of_items_name = driver.find_elements(*ProfileLocators.items_name)
    
        assert list_of_items_name[-1].text == title
        
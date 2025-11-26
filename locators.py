from selenium.webdriver.common.by import By

class LoginLocators:
    email_input = (By.NAME, 'email')
    password_input = (By.NAME, 'password')
    entry_button = (By.XPATH, '//div[@class="popUp_buttonRow__+W8JD"]//button[@type="submit"]')
    no_account_button = (By.XPATH, '//div[@class="popUp_buttonRow__+W8JD"]//button[text()="Нет аккаунта"]')
    password_recovery_button = (By.XPATH, '//div[@class="popUp_buttonRow__+W8JD"]//button[text()="Забыли пароль?"]')
    
class MainPageLocators:
    login_and_registration_button = (By.XPATH, '//button[text()="Вход и регистрация"]')
    SEARCH_INPUT = (By.XPATH, '//*[@id="root"]/div/div[2]/form/div[1]/div/div/input')
    add_item_button = (By.XPATH, '//button[text()="Разместить объявление"]')
    need_for_authorization_modal = (By.CLASS_NAME, 'homePage_modal__zSdUB')
    need_for_authorization_modal_h1 = (By.XPATH, '//div[@class="homePage_modal__zSdUB"]//h1')

    
class RegistrationLocators:
    email_input = (By.NAME, 'email')
    password_input = (By.NAME, 'password')
    submit_password_input = (By.NAME, 'submitPassword')
    create_account_button = (By.XPATH, '//button[text()="Создать аккаунт"]')
    already_have_account = (By.XPATH, '//button[text()="Уже есть аккаунт"]')
    
class AddItemLocators:
    name_input = (By.XPATH, '//input[@name="name"]')
    description_textarea = (By.XPATH, '//textarea[@name="description"]')
    price_input = (By.NAME, 'price')
    category_dropdown_button_close = (By.XPATH, '//input[@name="category"]/parent::*/button')
    city_dropdown_button_close = (By.XPATH, '//input[@name="city"]/parent::*/button')
    category_dropdown_button_open = (By.XPATH, '//input[@name="category"]/../..//button[@class="dropDownMenu_btn__o8ARs dropDownMenu_noDefault__wSKsP"]')
    city_dropdown_button_open = (By.XPATH, '//input[@name="city"]/../..//button[@class="dropDownMenu_btn__o8ARs dropDownMenu_noDefault__wSKsP"]')
    inactive_radio_button = (By.CLASS_NAME, 'radioUnput_inputRegular__FbVbr')
    publication_button = (By.XPATH, '//button[@type="submit"]')

class ProfileLocators:
    items_name = (By.XPATH, '//div[@class="about"]//h2')
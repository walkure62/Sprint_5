import pytest
from selenium import webdriver
from typing import Dict
import random
from const import Urls

@pytest.fixture
def test_user():
    return {
        'email': f"test_{random.randint(1000000000, 9999999999)}@gmail.com",
        'password': f"test_{random.randint(1000000000, 9999999999)}"
    }

@pytest.fixture    
def registered_user():
    return {
        'email': 'add_items@gmail.com',
        'password': '123'
    }

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(Urls.BASE_URL)
    yield driver
    driver.quit()

@pytest.fixture    
def price():
    return random.randint(1000, 60000)

@pytest.fixture    
def title():
    items = ["ноутбук", "смартфон", "планшет", "кроссовки", "велосипед", "пылесос", "диван", "телевизор", "матрас", "часы"]
    return random.choice(items)

@pytest.fixture  
def description():
    description = [
        "Продаю товар в хорошем состоянии.",
        "Технические характеристики зависят от модели. Подойдут для повседневного использования.",
        "В комплекте: зарядное устройство/кейс, оригинальная упаковка (если есть).",
        "Готов обсудить цену. Возможен торг при осмотре."
    ]
    return random.choice(description)


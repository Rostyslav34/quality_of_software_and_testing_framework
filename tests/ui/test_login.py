import pytest
from pages.login_page import LoginPage
from config.config import get_config

def test_user_login_interface(page):
    config = get_config()
    login_page = LoginPage(page)
    
    login_page.navigate(config["base_url"])
    # Перевіряємо запуск форми та введення даних
    login_page.login("andrew_test", "password123")
    
    assert page.url in config["base_url"]
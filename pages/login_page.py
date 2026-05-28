# pages/login_page.py
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        # Локатори для сайту Demoblaze
        self.login_nav_button = "#login2"
        self.username_input = "#loginusername"
        self.password_input = "#loginpassword"
        self.login_submit_button = "button[onclick='logIn()']"

    def login(self, username, password):
        self.logger.info(f"Executing login flow for user: {username}")
        self.click(self.login_nav_button)
        self.page.wait_for_selector(self.username_input)
        self.fill_text(self.username_input, username)
        self.fill_text(self.password_input, password)
        self.click(self.login_submit_button)
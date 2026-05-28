# pages/base_page.py
from utils.logger import get_logger

class BasePage:
    def __init__(self, page):
        self.page = page
        self.logger = get_logger(self.__class__.__name__)

    def navigate(self, url):
        self.logger.info(f"Opening URL: {url}")
        self.page.goto(url)

    def click(self, selector):
        self.logger.info(f"Performing click on: {selector}")
        self.page.click(selector)

    def fill_text(self, selector, text):
        self.logger.info(f"Typing text into {selector}")
        self.page.fill(selector, text)
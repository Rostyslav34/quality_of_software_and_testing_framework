import requests
from utils.logger import get_logger

class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.logger = get_logger(self.__class__.__name__)

    def get(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"[API GET] Request to: {url}")
        response = requests.get(url)
        self.logger.info(f"[API GET] Status Code: {response.status_code}")
        return response

    def post(self, endpoint, payload):
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"[API POST] Request to: {url} | Body: {payload}")
        response = requests.post(url, json=payload)
        self.logger.info(f"[API POST] Status Code: {response.status_code}")
        return response

    def delete(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"[API DELETE] Request to: {url}")
        response = requests.delete(url)
        self.logger.info(f"[API DELETE] Status Code: {response.status_code}")
        return response
import requests
import allure
from config.settings import BASE_URL, DEFAULT_TIMEOUT
from utils.logger import logger

class BaseClient:
    def __init__(self, base_url=BASE_URL, timeout=DEFAULT_TIMEOUT):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        # Базовые заголовки, если нужны
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def _log_request(self, method, url, **kwargs):
        """Логирование исходящего запроса"""
        logger.info(f"--> {method} {url}")
        if 'params' in kwargs:
            logger.debug(f"Params: {kwargs['params']}")
        if 'json' in kwargs:
            logger.debug(f"Body: {kwargs['json']}")
            # Прикрепляем тело запроса к Allure
            allure.attach(str(kwargs['json']), name="Request Body", attachment_type=allure.attachment_type.JSON)

    def _log_response(self, response):
        """Логирование ответа"""
        logger.info(f"<-- {response.status_code} {response.url}")
        logger.debug(f"Response body: {response.text[:500]}")  # Первые 500 символов
        # Прикрепляем тело ответа к Allure
        allure.attach(response.text[:2000], name="Response Body", attachment_type=allure.attachment_type.TEXT)

    def request(self, method, endpoint, **kwargs):
        """Универсальный метод для выполнения запросов"""
        url = f"{self.base_url}{endpoint}"
        kwargs.setdefault("timeout", self.timeout)

        self._log_request(method, url, **kwargs)
        response = self.session.request(method, url, **kwargs)
        self._log_response(response)
        return response

    def get(self, endpoint, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)
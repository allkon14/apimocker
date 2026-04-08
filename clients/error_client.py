import allure
from clients.base_client import BaseClient

class ErrorClient(BaseClient):
    @allure.step("GET /error/404 - симуляция ошибки 404")
    def get_404_error(self):
        return self.get("/error/404")

    @allure.step("GET /error/500 - симуляция ошибки 500")
    def get_500_error(self):
        return self.get("/error/500")

    @allure.step("GET /error/400 - симуляция ошибки валидации (400)")
    def get_validation_error(self):
        return self.get("/error/400")
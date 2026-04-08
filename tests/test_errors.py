import allure

@allure.feature("Error Handling")
@allure.story("Тестирование ответов с ошибками")
class TestErrorAPI:
    @allure.title("Симуляция ошибки 404 Not Found")
    def test_error_404(self, error_client):
        response = error_client.get_404_error()
        assert response.status_code == 404

    @allure.title("Симуляция ошибки 500 Internal Server Error")
    def test_error_500(self, error_client):
        response = error_client.get_500_error()
        assert response.status_code == 500

import allure
import time

@allure.feature("Users API")
@allure.story("CRUD операции с пользователями")
class TestUsersAPI:
    @allure.title("Получение всех пользователей")
    def test_get_all_users(self, users_client):
        response = users_client.get_all_users()
        assert response.status_code == 200
        body = response.json()
        assert "data" in body
        assert isinstance(body["data"], list)
        assert len(body["data"]) > 0

    @allure.title("Получение одного пользователя по ID")
    def test_get_user_by_id(self, users_client):
        user_id = 1
        response = users_client.get_user_by_id(user_id)
        assert response.status_code == 200
        user_data = response.json()["data"]
        assert user_data["id"] == user_id

    @allure.title("Создание нового пользователя (POST)")
    def test_create_user(self, users_client):
        unique_suffix = int(time.time() * 1000)  # миллисекунды
        new_user = {
            "name": "John Doe",
            "username": f"johndoe_{unique_suffix}",
            "email": f"john_{unique_suffix}@example.com",
            "phone": "5551234"
        }
        response = users_client.create_user(new_user)
        assert response.status_code == 201
        created = response.json()["data"]
        assert created["name"] == new_user["name"]
        assert "id" in created

    @allure.title("Удаление пользователя")
    def test_delete_user(self, users_client):
        # Создаём уникального пользователя
        unique_suffix = int(time.time() * 1000)
        new_user = {
            "name": "To Delete",
            "username": f"todelete_{unique_suffix}",
            "email": f"delete_{unique_suffix}@me.com",
            "phone": "5550000"
        }
        create_response = users_client.create_user(new_user)
        assert create_response.status_code == 201
        user_id = create_response.json()["data"]["id"]

        # Удаляем
        delete_response = users_client.delete_user(user_id)
        assert delete_response.status_code == 204

        # Проверяем, что удалён
        get_response = users_client.get_user_by_id(user_id)
        assert get_response.status_code == 404
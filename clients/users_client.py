import allure
from clients.base_client import BaseClient

class UsersClient(BaseClient):
    def __init__(self):
        super().__init__()

    @allure.step("GET /users - получить список всех пользователей")
    def get_all_users(self, params=None):
        return self.get("/users", params=params)

    @allure.step("GET /users/{user_id} - получить пользователя по ID")
    def get_user_by_id(self, user_id: int):
        return self.get(f"/users/{user_id}")

    @allure.step("POST /users - создать нового пользователя")
    def create_user(self, user_data: dict):
        return self.post("/users", json=user_data)

    @allure.step("PUT /users/{user_id} - полностью обновить пользователя")
    def update_user_put(self, user_id: int, user_data: dict):
        return self.put(f"/users/{user_id}", json=user_data)

    @allure.step("PATCH /users/{user_id} - частично обновить пользователя")
    def update_user_patch(self, user_id: int, user_data: dict):
        return self.patch(f"/users/{user_id}", json=user_data)

    @allure.step("DELETE /users/{user_id} - удалить пользователя")
    def delete_user(self, user_id: int):
        return self.delete(f"/users/{user_id}")
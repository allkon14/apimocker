import allure
from clients.base_client import BaseClient


class PostsClient(BaseClient):
    def __init__(self):
        super().__init__()

    @allure.step("GET /posts - получить все посты")
    def get_all_posts(self, params=None):
        return self.get("/posts", params=params)

    @allure.step("GET /posts/{post_id} - получить пост по ID")
    def get_post_by_id(self, post_id: int):
        return self.get(f"/posts/{post_id}")

    @allure.step("POST /posts - создать новый пост")
    def create_post(self, post_data: dict):
        return self.post("/posts", json=post_data)

    @allure.step("PUT /posts/{post_id} - полностью обновить пост")
    def update_post_put(self, post_id: int, post_data: dict):
        return self.put(f"/posts/{post_id}", json=post_data)

    @allure.step("PATCH /posts/{post_id} - частично обновить пост")
    def update_post_patch(self, post_id: int, post_data: dict):
        return self.patch(f"/posts/{post_id}", json=post_data)

    @allure.step("DELETE /posts/{post_id} - удалить пост")
    def delete_post(self, post_id: int):
        return self.delete(f"/posts/{post_id}")

    @allure.step("GET /posts/search - поиск постов")
    def search_posts(self, query: str):
        return self.get("/api/posts/search", params={"q": query})

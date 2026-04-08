import allure

@allure.feature("Posts API")
@allure.story("Работа с постами")
class TestPostsAPI:
    @allure.title("Создание поста")
    def test_create_post(self, posts_client):
        new_post = {
            "title": "Мой первый пост",
            "body": "Содержимое моего первого поста"
        }
        response = posts_client.create_post(new_post)
        assert response.status_code == 201
        data = response.json()["data"]
        assert data["title"] == new_post["title"]
        assert "id" in data

    @allure.title("Получение всех постов")
    def test_get_all_posts(self, posts_client):
        response = posts_client.get_all_posts()
        assert response.status_code == 200
        body = response.json()
        assert "data" in body
        assert isinstance(body["data"], list)
        assert len(body["data"]) > 0
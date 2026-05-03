import pytest
from framework.utils.api_client import APIClient


@pytest.fixture(scope="module")
def client():
    return APIClient()


class TestPostsAPI:
    """
    API test suite for /posts endpoint.
    Covers: CRUD operations, filtering, data validation.
    """

    @pytest.mark.api
    def test_get_all_posts_returns_200(self, client):
        response = client.get("/posts")
        assert response.status_code == 200

    @pytest.mark.api
    def test_get_all_posts_count(self, client):
        """Should return exactly 100 posts"""
        response = client.get("/posts")
        assert len(response.json()) == 100

    @pytest.mark.api
    def test_get_post_by_id(self, client):
        response = client.get("/posts/1")
        post = response.json()
        assert post["id"] == 1
        assert "title" in post
        assert "body" in post
        assert "userId" in post

    @pytest.mark.api
    def test_filter_posts_by_user(self, client):
        """GET /posts?userId=1 should return only posts for userId=1"""
        response = client.get("/posts", params={"userId": 1})
        posts = response.json()
        assert len(posts) > 0
        for post in posts:
            assert post["userId"] == 1

    @pytest.mark.api
    def test_create_post(self, client):
        payload = {
            "title": "SDET Automation Framework",
            "body": "Demonstrating shift-left testing practices with pytest and Robot Framework.",
            "userId": 1
        }
        response = client.post("/posts", payload=payload)
        assert response.status_code == 201
        created = response.json()
        assert created["title"] == payload["title"]
        assert "id" in created

    @pytest.mark.api
    def test_post_schema_validation(self, client):
        """Validate all required fields exist in post objects"""
        response = client.get("/posts")
        posts = response.json()
        required = {"id", "userId", "title", "body"}
        for post in posts[:10]:  # validate first 10
            assert required.issubset(post.keys())

    @pytest.mark.api
    def test_get_comments_for_post(self, client):
        """GET /posts/1/comments should return comments for post 1"""
        response = client.get("/posts/1/comments")
        assert response.status_code == 200
        comments = response.json()
        assert len(comments) > 0
        for comment in comments:
            assert comment["postId"] == 1

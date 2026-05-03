import pytest
from framework.utils.api_client import APIClient

# Using JSONPlaceholder — a free, public REST API for testing
# https://jsonplaceholder.typicode.com

@pytest.fixture(scope="module")
def client():
    return APIClient()


class TestUsersAPI:
    """
    API test suite for /users endpoint.
    Covers: status codes, schema validation, data integrity.
    """

    @pytest.mark.api
    def test_get_all_users_returns_200(self, client):
        """GET /users should return HTTP 200"""
        response = client.get("/users")
        assert response.status_code == 200

    @pytest.mark.api
    def test_get_all_users_returns_list(self, client):
        """GET /users should return a non-empty list"""
        response = client.get("/users")
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    @pytest.mark.api
    def test_get_all_users_schema(self, client):
        """Each user object must contain required fields"""
        response = client.get("/users")
        users = response.json()
        required_fields = {"id", "name", "username", "email", "phone", "website"}
        for user in users:
            assert required_fields.issubset(user.keys()), \
                f"User missing fields: {required_fields - user.keys()}"

    @pytest.mark.api
    def test_get_single_user_returns_200(self, client):
        """GET /users/1 should return HTTP 200"""
        response = client.get("/users/1")
        assert response.status_code == 200

    @pytest.mark.api
    def test_get_single_user_correct_id(self, client):
        """GET /users/1 should return user with id=1"""
        response = client.get("/users/1")
        user = response.json()
        assert user["id"] == 1

    @pytest.mark.api
    def test_get_nonexistent_user_returns_404(self, client):
        """GET /users/9999 should return HTTP 404"""
        response = client.get("/users/9999")
        assert response.status_code == 404

    @pytest.mark.api
    def test_create_user_returns_201(self, client):
        """POST /users should return HTTP 201 with created user data"""
        payload = {
            "name": "Rahul Vishwakarma",
            "username": "rahulllkarma",
            "email": "realrahulkarma@gmail.com"
        }
        response = client.post("/users", payload=payload)
        assert response.status_code == 201
        created = response.json()
        assert created["name"] == payload["name"]
        assert created["email"] == payload["email"]
        assert "id" in created

    @pytest.mark.api
    def test_update_user_returns_200(self, client):
        """PUT /users/1 should return HTTP 200 with updated data"""
        payload = {"name": "Rahul V Updated"}
        response = client.put("/users/1", payload=payload)
        assert response.status_code == 200

    @pytest.mark.api
    def test_delete_user_returns_200(self, client):
        """DELETE /users/1 should return HTTP 200"""
        response = client.delete("/users/1")
        assert response.status_code == 200

    @pytest.mark.api
    def test_response_content_type_is_json(self, client):
        """Response Content-Type header should be application/json"""
        response = client.get("/users/1")
        assert "application/json" in response.headers.get("Content-Type", "")

    @pytest.mark.api
    def test_response_time_under_threshold(self, client):
        """API response should be received within 3 seconds"""
        response = client.get("/users")
        assert response.elapsed.total_seconds() < 3.0, \
            f"Response too slow: {response.elapsed.total_seconds()}s"

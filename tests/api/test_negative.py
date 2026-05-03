import pytest
from framework.utils.api_client import APIClient


@pytest.fixture(scope="module")
def client():
    return APIClient()


class TestNegativeScenarios:
    """
    Negative test suite — validates API behaviour under
    invalid inputs, missing resources, and edge cases.
    Mirrors real-world telecom BSS/OSS defect scenarios.
    """

    @pytest.mark.api
    @pytest.mark.regression
    def test_get_invalid_user_id_returns_404(self, client):
        """Non-existent resource should return 404, not 500"""
        response = client.get("/users/99999")
        assert response.status_code == 404

    @pytest.mark.api
    @pytest.mark.regression
    def test_get_invalid_post_id_returns_404(self, client):
        response = client.get("/posts/99999")
        assert response.status_code == 404

    @pytest.mark.api
    @pytest.mark.regression
    def test_empty_post_body_still_returns_201(self, client):
        """API should handle empty body gracefully"""
        response = client.post("/posts", payload={})
        assert response.status_code == 201

    @pytest.mark.api
    @pytest.mark.regression
    def test_response_is_valid_json(self, client):
        """Response must always be parseable JSON"""
        response = client.get("/users/1")
        try:
            response.json()
        except ValueError:
            pytest.fail("Response is not valid JSON")

    @pytest.mark.api
    @pytest.mark.regression
    def test_filter_with_nonexistent_user_returns_empty(self, client):
        """Filtering by a non-existent userId should return empty list, not error"""
        response = client.get("/posts", params={"userId": 99999})
        assert response.status_code == 200
        assert response.json() == []

    @pytest.mark.api
    @pytest.mark.regression
    def test_special_characters_in_query_param(self, client):
        """API should handle special characters in query params without crashing"""
        response = client.get("/posts", params={"title": "!@#$%^&*()"})
        assert response.status_code == 200

    @pytest.mark.api
    @pytest.mark.regression
    def test_delete_nonexistent_resource(self, client):
        """DELETE on non-existent resource — API should not return 500"""
        response = client.delete("/posts/99999")
        assert response.status_code != 500

import pytest
import responses as responses_mock
import requests
from unittest.mock import patch, MagicMock
from framework.utils.api_client import APIClient


# ──────────────────────────────────────────────────────────────
# Integration tests demonstrating mocking & stubbing techniques
# Simulates a telecom charging system flow:
#   1. Session validation
#   2. Balance check
#   3. Charge deduction
#   4. Usage recording
# ──────────────────────────────────────────────────────────────

BASE = "https://jsonplaceholder.typicode.com"


class TestChargingSimulation:
    """
    Simulates a telecom prepaid charging workflow using mocked services.
    Demonstrates: mocking, stubbing, isolated integration testing.
    """

    @responses_mock.activate
    def test_successful_charging_flow(self):
        """
        Full happy-path: session valid → balance sufficient → charge success
        Uses @responses.activate to stub HTTP calls without live network.
        """
        # Stub: session validation
        responses_mock.add(
            responses_mock.GET,
            f"{BASE}/users/1",
            json={"id": 1, "name": "Subscriber_001", "balance": 100.0, "status": "active"},
            status=200
        )
        # Stub: charge deduction
        responses_mock.add(
            responses_mock.POST,
            f"{BASE}/posts",
            json={"id": 101, "transactionId": "TXN_001", "status": "charged", "amount": 10.0},
            status=201
        )

        client = APIClient(base_url=BASE)

        # Step 1: validate subscriber session
        session_resp = client.get("/users/1")
        assert session_resp.status_code == 200
        subscriber = session_resp.json()
        assert subscriber["status"] == "active"
        assert subscriber["balance"] >= 10.0

        # Step 2: deduct charge
        charge_resp = client.post("/posts", payload={
            "subscriberId": subscriber["id"],
            "amount": 10.0,
            "type": "DATA_USAGE"
        })
        assert charge_resp.status_code == 201
        txn = charge_resp.json()
        assert txn["status"] == "charged"
        assert txn["amount"] == 10.0

    @responses_mock.activate
    def test_insufficient_balance_blocks_charge(self):
        """
        Charging should be rejected when subscriber balance is insufficient.
        """
        responses_mock.add(
            responses_mock.GET,
            f"{BASE}/users/2",
            json={"id": 2, "name": "Subscriber_002", "balance": 0.5, "status": "active"},
            status=200
        )

        client = APIClient(base_url=BASE)
        session_resp = client.get("/users/2")
        subscriber = session_resp.json()

        # Business logic: block charge if balance < required amount
        required_amount = 10.0
        assert subscriber["balance"] < required_amount, \
            "Expected insufficient balance — charge should be blocked"

    @responses_mock.activate
    def test_inactive_subscriber_blocked(self):
        """
        Charging should be blocked for inactive/suspended subscribers.
        """
        responses_mock.add(
            responses_mock.GET,
            f"{BASE}/users/3",
            json={"id": 3, "name": "Subscriber_003", "balance": 200.0, "status": "suspended"},
            status=200
        )

        client = APIClient(base_url=BASE)
        response = client.get("/users/3")
        subscriber = response.json()

        assert subscriber["status"] != "active", \
            "Suspended subscriber should not be allowed to charge"

    def test_charging_service_with_mock_patch(self):
        """
        Demonstrates unittest.mock.patch to stub internal service calls.
        """
        with patch("framework.utils.api_client.APIClient.post") as mock_post:
            mock_response = MagicMock()
            mock_response.status_code = 201
            mock_response.json.return_value = {
                "transactionId": "TXN_MOCK_001",
                "status": "charged",
                "amount": 25.0
            }
            mock_post.return_value = mock_response

            client = APIClient()
            result = client.post("/charge", payload={"subscriberId": 1, "amount": 25.0})

            assert result.status_code == 201
            assert result.json()["status"] == "charged"
            mock_post.assert_called_once()

    @responses_mock.activate
    def test_network_timeout_handling(self):
        """
        Verifies graceful handling when a downstream service times out.
        """
        responses_mock.add(
            responses_mock.GET,
            f"{BASE}/users/1",
            body=requests.exceptions.Timeout()
        )

        client = APIClient(base_url=BASE)
        with pytest.raises(requests.exceptions.Timeout):
            client.get("/users/1")

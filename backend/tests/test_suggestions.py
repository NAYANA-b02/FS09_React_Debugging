from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_search_returns_three_suggestions():
    response = client.post(
        "/suggestions/search",
        json={
            "query": "I cannot login to my account",
            "top_k": 3
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_suggestions"] == 3
    assert len(data["suggestions"]) == 3


def test_suggestions_contain_required_fields():
    response = client.post(
        "/suggestions/search",
        json={
            "query": "My payment failed",
            "top_k": 3
        }
    )

    assert response.status_code == 200

    suggestion = response.json()["suggestions"][0]

    assert "ticket_id" in suggestion
    assert "title" in suggestion
    assert "status" in suggestion
    assert "similarity_score" in suggestion


def test_empty_query_is_rejected():
    response = client.post(
        "/suggestions/search",
        json={
            "query": "",
            "top_k": 3
        }
    )

    assert response.status_code == 422


def test_top_k_limit():
    response = client.post(
        "/suggestions/search",
        json={
            "query": "Login problem",
            "top_k": 3
        }
    )

    assert response.status_code == 200
    assert len(response.json()["suggestions"]) <= 3
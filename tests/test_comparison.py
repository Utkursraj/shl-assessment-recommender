from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_comparison_request():
    response = client.post(
        "/chat",
        json={
            "messages": [
                {
                    "role": "user",
                    "content": "Compare SQL and coding assessments for an AI intern.",
                }
            ]
        },
    )

    body = response.json()

    assert response.status_code == 200
    assert 1 <= len(body["recommendations"]) <= 10
    assert "compare" in body["reply"].lower() or "comparison" in body["reply"].lower()
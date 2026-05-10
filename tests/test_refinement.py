from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_refinement_request():
    response = client.post(
        "/chat",
        json={
            "messages": [
                {
                    "role": "user",
                    "content": "I need assessments for an AI engineering intern with SQL and coding skills.",
                },
                {
                    "role": "assistant",
                    "content": "I found 5 SHL recommendations.",
                },
                {
                    "role": "user",
                    "content": "Only focus on SQL.",
                },
            ]
        },
    )

    body = response.json()

    assert response.status_code == 200
    assert 1 <= len(body["recommendations"]) <= 10
    assert "refined" in body["reply"].lower()
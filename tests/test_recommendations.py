from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_recommendations_are_returned():
    response = client.post(
        "/chat",
        json={
            "messages": [
                {
                    "role": "user",
                    "content": "I need assessments for an AI engineering intern with SQL and coding skills.",
                }
            ]
        },
    )

    body = response.json()

    assert response.status_code == 200
    assert 1 <= len(body["recommendations"]) <= 10
    assert body["end_of_conversation"] is True

    for rec in body["recommendations"]:
        assert rec["name"]
        assert rec["url"].startswith("https://www.shl.com/")
        assert rec["test_type"]
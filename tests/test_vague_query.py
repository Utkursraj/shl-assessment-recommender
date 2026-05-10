from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_vague_query_clarifies():
    response = client.post(
        "/chat",
        json={
            "messages": [
                {
                    "role": "user",
                    "content": "assessment",
                }
            ]
        },
    )

    body = response.json()

    assert response.status_code == 200
    assert body["recommendations"] == []
    assert body["end_of_conversation"] is False
    assert "details" in body["reply"].lower()
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_chat_response_schema():
    response = client.post(
        "/chat",
        json={
            "messages": [
                {
                    "role": "user",
                    "content": "I need coding assessments for an AI intern.",
                }
            ]
        },
    )

    body = response.json()

    assert response.status_code == 200
    assert "reply" in body
    assert "recommendations" in body
    assert "end_of_conversation" in body
    assert isinstance(body["recommendations"], list)
from fastapi.testclient import TestClient

from app.catalog_loader import catalog_urls
from app.main import app


client = TestClient(app)


def test_recommendation_urls_are_from_catalog():
    allowed = catalog_urls()

    response = client.post(
        "/chat",
        json={
            "messages": [
                {
                    "role": "user",
                    "content": "Recommend coding and SQL assessments for an AI intern.",
                }
            ]
        },
    )

    body = response.json()

    for rec in body["recommendations"]:
        assert rec["url"] in allowed
from typing import Any

from app.catalog_loader import catalog_urls
from app.config import settings
from app.schemas import Recommendation


def validate_recommendations(
    items: list[dict[str, Any]],
) -> list[Recommendation]:
    allowed_urls = catalog_urls()

    valid = []

    seen_urls = set()

    for item in items:
        url = item.get("url", "")

        if not url:
            continue

        if url not in allowed_urls:
            continue

        if url in seen_urls:
            continue

        valid.append(
            Recommendation(
                name=item.get("name", "").strip(),
                url=url,
                test_type=item.get("test_type", "General").strip() or "General",
            )
        )

        seen_urls.add(url)

        if len(valid) >= settings.max_recommendations:
            break

    return valid
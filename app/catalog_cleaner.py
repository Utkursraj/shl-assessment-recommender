import json
from typing import Any


DISALLOWED_KEYWORDS = [
    "job solution",
    "job solutions",
    "bundle",
    "package",
    "pre-packaged",
]


INDIVIDUAL_TEST_KEYWORDS = [
    "test",
    "ability",
    "personality",
    "behavior",
    "simulation",
    "judgment",
    "skills",
]


def is_prepackaged_solution(product: dict[str, Any]) -> bool:
    text = (
        f"{product.get('name', '')} "
        f"{product.get('description', '')}"
    ).lower()

    return any(
        keyword in text
        for keyword in DISALLOWED_KEYWORDS
    )


def looks_like_individual_test(
    product: dict[str, Any],
) -> bool:
    text = (
        f"{product.get('name', '')} "
        f"{product.get('description', '')}"
    ).lower()

    return any(
        keyword in text
        for keyword in INDIVIDUAL_TEST_KEYWORDS
    )


def normalize_test_type(
    product: dict[str, Any],
) -> str:
    text = (
        f"{product.get('name', '')} "
        f"{product.get('description', '')}"
    ).lower()

    if "personality" in text:
        return "Personality"

    if "cognitive" in text or "ability" in text:
        return "Cognitive Ability"

    if "coding" in text or "technical" in text:
        return "Technical"

    if "behavior" in text:
        return "Behavioral"

    if "simulation" in text:
        return "Simulation"

    return "General"


def clean_catalog(
    raw_catalog: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    cleaned = []

    seen_urls = set()

    for product in raw_catalog:
        url = product.get("url", "").strip()

        if not url:
            continue

        if url in seen_urls:
            continue

        if is_prepackaged_solution(product):
            continue

        if not looks_like_individual_test(product):
            continue

        cleaned_product = {
            "name": product["name"].strip(),
            "url": url,
            "description": product.get(
                "description",
                "",
            ).strip(),
            "test_type": normalize_test_type(product),
        }

        cleaned.append(cleaned_product)

        seen_urls.add(url)

    return cleaned


def save_clean_catalog(
    catalog: list[dict[str, Any]],
    output_path: str,
) -> None:
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            catalog,
            file,
            indent=2,
            ensure_ascii=False,
        )
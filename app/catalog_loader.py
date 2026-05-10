import json
from functools import lru_cache
from pathlib import Path
from typing import Any


CATALOG_PATH = Path("data/shl_catalog_clean.json")


@lru_cache(maxsize=1)
def load_catalog() -> list[dict[str, Any]]:
    if not CATALOG_PATH.exists():
        return []

    with open(CATALOG_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        return []

    return data


def catalog_urls() -> set[str]:
    return {item["url"] for item in load_catalog() if "url" in item}
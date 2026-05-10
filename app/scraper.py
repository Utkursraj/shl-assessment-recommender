import json
from typing import Any

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://www.shl.com"

SEED_URLS = [
    "https://www.shl.com/solutions/products/product-catalog/view/automata-pro-new/",
    "https://www.shl.com/solutions/products/product-catalog/view/automata-sql-new/",
    "https://www.shl.com/solutions/products/product-catalog/view/c-programming-new-4122/",
    "https://www.shl.com/solutions/products/product-catalog/view/econometrics-new/",
    "https://www.shl.com/solutions/products/product-catalog/view/professional-8-0-jfa/",
]


HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def fetch_html(url: str) -> str:
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    return response.text


def extract_after_heading(soup: BeautifulSoup, heading: str) -> str:
    node = soup.find(
        lambda tag: tag.name in ["h2", "h3", "h4"]
        and heading.lower() in tag.get_text(" ", strip=True).lower()
    )

    if not node:
        return ""

    parts = []
    for sibling in node.find_next_siblings():
        if sibling.name in ["h2", "h3", "h4"]:
            break
        text = sibling.get_text(" ", strip=True)
        if text:
            parts.append(text)

    return " ".join(parts)


def parse_product_page(url: str) -> dict[str, Any]:
    soup = BeautifulSoup(fetch_html(url), "lxml")

    title = soup.find("h1")
    name = title.get_text(" ", strip=True) if title else url.rstrip("/").split("/")[-1]

    description = extract_after_heading(soup, "Description")
    job_levels = extract_after_heading(soup, "Job levels")
    assessment_length = extract_after_heading(soup, "Assessment length")
    test_type = extract_after_heading(soup, "Test Type")

    return {
        "name": name,
        "url": url,
        "description": description,
        "job_levels": job_levels,
        "assessment_length": assessment_length,
        "test_type": test_type or "General",
    }


def scrape_catalog() -> list[dict[str, Any]]:
    products = []

    for url in SEED_URLS:
        try:
            products.append(parse_product_page(url))
        except Exception as exc:
            print(f"Skipping {url}: {exc}")

    return products


def save_raw_catalog(products: list[dict[str, Any]], output_path: str) -> None:
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(products, file, indent=2, ensure_ascii=False)
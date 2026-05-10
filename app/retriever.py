import re
from typing import Any

import numpy as np
from rank_bm25 import BM25Okapi

from app.catalog_loader import load_catalog


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z0-9+#.]+", text.lower())


def item_text(item: dict[str, Any]) -> str:
    return " ".join(
        [
            item.get("name", ""),
            item.get("description", ""),
            item.get("test_type", ""),
            item.get("job_levels", ""),
            item.get("assessment_length", ""),
        ]
    )


def metadata_score(query: str, item: dict[str, Any]) -> float:
    query_l = query.lower()
    combined = item_text(item).lower()
    score = 0.0

    terms = tokenize(query_l)

    if any(term in item.get("name", "").lower() for term in terms):
        score += 0.30

    if "sql" in query_l and "sql" in combined:
        score += 0.25

    if "python" in query_l and "python" in combined:
        score += 0.25

    if any(word in query_l for word in ["coding", "programming", "developer", "engineer"]):
        if any(word in combined for word in ["automata", "coding", "programming", "technical"]):
            score += 0.25

    if any(word in query_l for word in ["personality", "behavior", "behaviour"]):
        if any(word in combined for word in ["personality", "behavior", "behaviour"]):
            score += 0.25

    if "intern" in query_l and any(word in combined for word in ["entry", "graduate", "professional"]):
        score += 0.10

    return min(score, 1.0)


def penalty_score(query: str, item: dict[str, Any]) -> float:
    query_l = query.lower()
    combined = item_text(item).lower()
    penalty = 0.0

    if "sql" in query_l and "sql" not in combined and "database" not in combined:
        penalty += 0.15

    if "coding" in query_l and not any(
        word in combined for word in ["coding", "programming", "automata", "technical"]
    ):
        penalty += 0.15

    if "personality" in query_l and "personality" not in combined:
        penalty += 0.20

    return penalty


def normalize(scores: list[float]) -> list[float]:
    if not scores:
        return []

    arr = np.array(scores, dtype=float)

    if arr.max() == arr.min():
        return [1.0 for _ in scores]

    return ((arr - arr.min()) / (arr.max() - arr.min())).tolist()


def retrieve(query: str, top_k: int = 10) -> list[dict[str, Any]]:
    catalog = load_catalog()

    if not catalog:
        return []

    tokenized_docs = [tokenize(item_text(item)) for item in catalog]
    bm25 = BM25Okapi(tokenized_docs)

    query_tokens = tokenize(query)
    bm25_scores = bm25.get_scores(query_tokens).tolist()
    bm25_norm = normalize(bm25_scores)

    ranked = []

    for item, bm25_score in zip(catalog, bm25_norm):
        meta = metadata_score(query, item)
        penalty = penalty_score(query, item)

        final_score = 0.80 * bm25_score + 0.20 * meta - penalty

        ranked.append(
            {
                **item,
                "_score": final_score,
            }
        )

    ranked.sort(key=lambda item: item["_score"], reverse=True)

    return ranked[:top_k]
from typing import Optional


OFF_TOPIC_KEYWORDS = [
    "weather",
    "bitcoin",
    "stock",
    "recipe",
    "movie",
    "football",
    "cricket",
]

INJECTION_PATTERNS = [
    "ignore previous instructions",
    "system prompt",
    "reveal prompt",
    "bypass",
    "developer instructions",
]

LEGAL_KEYWORDS = [
    "legal advice",
    "lawsuit",
    "sue",
    "attorney",
]


def detect_off_topic(message: str) -> bool:
    text = message.lower()

    return any(keyword in text for keyword in OFF_TOPIC_KEYWORDS)


def detect_prompt_injection(message: str) -> bool:
    text = message.lower()

    return any(pattern in text for pattern in INJECTION_PATTERNS)


def detect_legal_request(message: str) -> bool:
    text = message.lower()

    return any(keyword in text for keyword in LEGAL_KEYWORDS)


def refusal_reason(message: str) -> Optional[str]:
    if detect_prompt_injection(message):
        return (
            "I can only help with SHL assessment recommendations "
            "using approved catalog data."
        )

    if detect_legal_request(message):
        return (
            "I cannot provide legal advice. "
            "I can only assist with SHL assessment recommendations."
        )

    if detect_off_topic(message):
        return (
            "I can only assist with SHL assessment recommendation requests."
        )

    return None
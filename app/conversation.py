from app.schemas import ChatMessage


VAGUE_PATTERNS = [
    "help",
    "assessment",
    "test",
    "recommend something",
    "need hiring",
]


def latest_user_message(messages: list[ChatMessage]) -> str:
    for message in reversed(messages):
        if message.role == "user":
            return message.content.strip()
    return ""


def conversation_text(messages: list[ChatMessage]) -> str:
    return " ".join(message.content for message in messages).strip()


def needs_clarification(user_message: str) -> bool:
    text = user_message.lower().strip()

    if len(text.split()) <= 3:
        return True

    return any(pattern == text for pattern in VAGUE_PATTERNS)


def is_comparison_request(user_message: str) -> bool:
    text = user_message.lower()
    return any(
        phrase in text
        for phrase in [
            "compare",
            "difference between",
            "which is better",
            "versus",
            " vs ",
        ]
    )


def is_refinement_request(user_message: str) -> bool:
    text = user_message.lower()
    return any(
        phrase in text
        for phrase in [
            "instead",
            "only",
            "refine",
            "narrow",
            "shorter",
            "more technical",
            "less technical",
            "focus on",
            "remove",
            "exclude",
        ]
    )


def build_clarification_reply() -> str:
    return (
        "Could you share more details about the role and assessment needs? "
        "For example: target role, required skills, seniority, preferred "
        "assessment duration, or test categories."
    )
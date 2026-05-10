from app.conversation import (
    latest_user_message,
    conversation_text,
    needs_clarification,
    build_clarification_reply,
    is_comparison_request,
    is_refinement_request,
)
from app.guardrails import refusal_reason
from app.retriever import retrieve
from app.schemas import ChatRequest, ChatResponse
from app.validator import validate_recommendations


def build_recommendation_reply(count: int) -> str:
    return (
        f"I found {count} SHL Individual Test Solution recommendation"
        f"{'' if count == 1 else 's'} from the cleaned catalog."
    )


def build_comparison_reply(recommendations) -> str:
    names = [item.name for item in recommendations[:3]]

    if len(names) < 2:
        return (
            "I found one matching SHL assessment, "
            "so there is not enough catalog data to compare multiple options."
        )

    return (
        "Here is a catalog-grounded comparison: "
        + "; ".join(names)
        + ". Use technical assessments for coding/database skills "
        "and behavioral assessments for role-fit evaluation."
    )


def build_refinement_reply(count: int) -> str:
    return (
        f"I refined the recommendation set using the updated constraints "
        f"and found {count} catalog-grounded option"
        f"{'' if count == 1 else 's'}."
    )


def generate_response(request: ChatRequest) -> ChatResponse:
    user_message = latest_user_message(request.messages)

    refusal = refusal_reason(user_message)

    if refusal:
        return ChatResponse(
            reply=refusal,
            recommendations=[],
            end_of_conversation=False,
        )

    if needs_clarification(user_message):
        return ChatResponse(
            reply=build_clarification_reply(),
            recommendations=[],
            end_of_conversation=False,
        )

    query = conversation_text(request.messages)

    retrieved_items = retrieve(query, top_k=10)

    recommendations = validate_recommendations(retrieved_items)

    if not recommendations:
        return ChatResponse(
            reply=(
                "I could not find a safe catalog-grounded SHL Individual "
                "Test Solution recommendation for that request."
            ),
            recommendations=[],
            end_of_conversation=False,
        )

    if is_comparison_request(user_message):
        return ChatResponse(
            reply=build_comparison_reply(recommendations),
            recommendations=recommendations[:5],
            end_of_conversation=True,
        )

    if is_refinement_request(user_message):
        return ChatResponse(
            reply=build_refinement_reply(len(recommendations)),
            recommendations=recommendations,
            end_of_conversation=True,
        )

    return ChatResponse(
        reply=build_recommendation_reply(len(recommendations)),
        recommendations=recommendations,
        end_of_conversation=True,
    )

# This module initializes the Groq GPT-OSS-20B model.

from langchain_groq import ChatGroq

from app.config import Settings, get_settings


def get_groq_chat_model(
    settings: Settings | None = None,
) -> ChatGroq:
    """
    Initialize the Groq GPT-OSS-20B model.
    """

    config = settings or get_settings()

    return ChatGroq(
        api_key=config.groq_api_key,
        model=config.groq_model,
        reasoning_effort=config.groq_reasoning_effort,
        model_kwargs={
            "include_reasoning": False,
        },
        timeout=30,
        max_retries=2,
    )


from unittest.mock import patch

from pydantic import SecretStr

from app.config import Settings
from app.llm.groq_client import get_groq_chat_model


def test_groq_client_initialization():

    settings = Settings(
        _env_file=None,  # pyright: ignore[reportCallIssue]
        groq_api_key=SecretStr("test-api-key"),
        groq_model="openai/gpt-oss-20b",
        groq_reasoning_effort="medium",
    )

    with patch(
        "app.llm.groq_client.ChatGroq"
    ) as mock_chat_groq:

        get_groq_chat_model(settings)

        mock_chat_groq.assert_called_once()

        kwargs = mock_chat_groq.call_args.kwargs

        assert kwargs["model"] == "openai/gpt-oss-20b"

        assert kwargs["api_key"] == settings.groq_api_key

        assert kwargs["reasoning_effort"] == "medium"

        assert kwargs["model_kwargs"] == {
            "include_reasoning": False
        }

        assert kwargs["timeout"] == 30

        assert kwargs["max_retries"] == 2

        # Temperature is intentionally not specified.
        assert "temperature" not in kwargs

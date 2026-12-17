
import pytest

from pydantic import ValidationError

from app.config import Settings


def test_settings_load_successfully(monkeypatch):

    monkeypatch.setenv(
        "GROQ_API_KEY", "test-api-key"
    )

    monkeypatch.setenv(
        "GROQ_MODEL", "openai/gpt-oss-20b"
    )

    settings = Settings(
        _env_file=None  # pyright: ignore[reportCallIssue]
    )

    assert settings.groq_model == "openai/gpt-oss-20b"

    assert (
        settings.groq_api_key.get_secret_value()
        == "test-api-key"
    )


def test_settings_require_groq_api_key(monkeypatch):

    monkeypatch.delenv(
        "GROQ_API_KEY", raising=False
    )

    with pytest.raises(ValidationError):
        Settings(
            _env_file=None  # pyright: ignore[reportCallIssue]
        )


def test_default_reasoning_effort(monkeypatch):

    monkeypatch.setenv(
        "GROQ_API_KEY", "test-api-key"
    )

    monkeypatch.delenv(
        "GROQ_REASONING_EFFORT", raising=False
    )

    settings = Settings(
        _env_file=None  # pyright: ignore[reportCallIssue]
    )

    assert settings.groq_reasoning_effort == "medium"

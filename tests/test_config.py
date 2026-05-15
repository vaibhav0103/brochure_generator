"""Tests for LLM provider configuration."""

import os

import pytest

from brochure_generator.config import get_settings


def test_default_provider_is_gemini():
    settings = get_settings("gemini")
    assert settings.provider == "gemini"
    assert settings.use_json_response_format is True


def test_ollama_provider():
    settings = get_settings("ollama")
    assert settings.provider == "ollama"
    assert settings.model == settings.model_brochure
    assert settings.use_json_response_format is False


def test_unknown_provider_exits(monkeypatch):
    monkeypatch.setattr("sys.argv", ["brochure-gen"])
    with pytest.raises(SystemExit):
        get_settings("openai")

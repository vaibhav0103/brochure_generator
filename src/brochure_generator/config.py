"""Environment configuration and LLM clients (Gemini or Ollama)."""

from dataclasses import dataclass
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

GEMINI_BASE_URL = os.getenv(
    "GEMINI_BASE_URL",
    "https://generativelanguage.googleapis.com/v1beta/openai/",
)
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
GEMINI_MODEL_BROCHURE = os.getenv("GEMINI_MODEL_BROCHURE", "gemini-2.5-flash-lite")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")


@dataclass(frozen=True)
class LlmSettings:
    provider: str
    model: str
    model_brochure: str
    use_json_response_format: bool


def get_settings(provider: str | None = None) -> LlmSettings:
    """Resolve provider and models from CLI flag or LLM_PROVIDER env (default: gemini)."""
    name = (provider or os.getenv("LLM_PROVIDER", "gemini")).strip().lower()
    if name == "gemini":
        return LlmSettings(
            provider="gemini",
            model=GEMINI_MODEL,
            model_brochure=GEMINI_MODEL_BROCHURE,
            use_json_response_format=True,
        )
    if name == "ollama":
        return LlmSettings(
            provider="ollama",
            model=OLLAMA_MODEL,
            model_brochure=OLLAMA_MODEL,
            use_json_response_format=False,
        )
    print(
        f"Unknown provider '{name}'. Use 'gemini' or 'ollama'.",
        file=sys.stderr,
    )
    sys.exit(1)


def get_client(settings: LlmSettings) -> OpenAI:
    if settings.provider == "gemini":
        key = os.getenv("GOOGLE_API_KEY", "").strip()
        if not key:
            print(
                "GOOGLE_API_KEY is not set. Copy .env.example to .env and add your key "
                "from https://aistudio.google.com/apikey",
                file=sys.stderr,
            )
            sys.exit(1)
        return OpenAI(base_url=GEMINI_BASE_URL, api_key=key)

    return OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")


def load_llm(provider: str | None = None) -> tuple[LlmSettings, OpenAI]:
    settings = get_settings(provider)
    return settings, get_client(settings)

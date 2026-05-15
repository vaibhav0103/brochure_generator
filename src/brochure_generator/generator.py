"""Generate brochure markdown via Gemini or Ollama."""

import sys

from openai import OpenAI

from brochure_generator.config import LlmSettings
from brochure_generator.content import get_brochure_user_prompt
from brochure_generator.prompts import BROCHURE_SYSTEM_PROMPT


def create_brochure(
    client: OpenAI,
    settings: LlmSettings,
    company_name: str,
    url: str,
    *,
    quiet: bool = False,
) -> str:
    if not quiet:
        print(
            f"Generating brochure for {company_name} using "
            f"{settings.provider}/{settings.model_brochure}",
            file=sys.stderr,
        )

    response = client.chat.completions.create(
        model=settings.model_brochure,
        messages=[
            {"role": "system", "content": BROCHURE_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": get_brochure_user_prompt(
                    client, settings, company_name, url, quiet=quiet
                ),
            },
        ],
    )
    return response.choices[0].message.content or ""


def stream_brochure(
    client: OpenAI,
    settings: LlmSettings,
    company_name: str,
    url: str,
    *,
    quiet: bool = False,
) -> str:
    if not quiet:
        print(
            f"Streaming brochure for {company_name} using "
            f"{settings.provider}/{settings.model}",
            file=sys.stderr,
        )

    stream = client.chat.completions.create(
        model=settings.model,
        messages=[
            {"role": "system", "content": BROCHURE_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": get_brochure_user_prompt(
                    client, settings, company_name, url, quiet=quiet
                ),
            },
        ],
        stream=True,
    )
    response = ""
    for chunk in stream:
        piece = chunk.choices[0].delta.content or ""
        response += piece
        print(piece, end="", flush=True)
    if response:
        print()
    return response

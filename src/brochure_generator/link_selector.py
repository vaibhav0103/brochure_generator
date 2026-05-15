"""Use an LLM to pick brochure-relevant links from a company website."""

import json
import re
import sys
from typing import Any

from openai import OpenAI

from brochure_generator.config import LlmSettings
from brochure_generator.prompts import LINK_SYSTEM_PROMPT, links_user_prompt
from brochure_generator.scraper import fetch_website_links


def _parse_links_json(text: str) -> dict[str, Any]:
    """Parse model output as JSON; tolerate markdown fences (common with Ollama)."""
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    return json.loads(text)


def select_relevant_links(
    client: OpenAI,
    settings: LlmSettings,
    url: str,
    *,
    quiet: bool = False,
) -> dict[str, Any]:
    if not quiet:
        print(
            f"Selecting relevant links for {url} using {settings.provider}/{settings.model}",
            file=sys.stderr,
        )

    links = fetch_website_links(url)
    kwargs: dict[str, Any] = {
        "model": settings.model,
        "messages": [
            {"role": "system", "content": LINK_SYSTEM_PROMPT},
            {"role": "user", "content": links_user_prompt(url, links)},
        ],
    }
    if settings.use_json_response_format:
        kwargs["response_format"] = {"type": "json_object"}

    response = client.chat.completions.create(**kwargs)
    result = _parse_links_json(response.choices[0].message.content or "{}")
    if not quiet:
        count = len(result.get("links", []))
        print(f"Found {count} relevant links", file=sys.stderr)
    return result

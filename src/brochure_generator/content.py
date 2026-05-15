"""Assemble scraped page content for brochure generation."""

from openai import OpenAI

from brochure_generator.config import LlmSettings
from brochure_generator.link_selector import select_relevant_links
from brochure_generator.scraper import fetch_website_contents


def fetch_page_and_all_relevant_links(
    client: OpenAI,
    settings: LlmSettings,
    url: str,
    *,
    quiet: bool = False,
) -> str:
    contents = fetch_website_contents(url)
    relevant_links = select_relevant_links(client, settings, url, quiet=quiet)
    result = f"## Landing Page:\n\n{contents}\n## Relevant Links:\n"
    for link in relevant_links.get("links", []):
        result += f"\n\n### Link: {link['type']}\n"
        result += fetch_website_contents(link["url"])
    return result


def get_brochure_user_prompt(
    client: OpenAI,
    settings: LlmSettings,
    company_name: str,
    url: str,
    *,
    quiet: bool = False,
) -> str:
    user_prompt = f"""
You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages;
use this information to build a short brochure of the company in markdown without code blocks.

"""
    user_prompt += fetch_page_and_all_relevant_links(
        client, settings, url, quiet=quiet
    )
    return user_prompt[:5_000]

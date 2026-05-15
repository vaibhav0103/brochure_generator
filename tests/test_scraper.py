"""Tests for website scraping helpers."""

import responses

from brochure_generator.scraper import fetch_website_contents, fetch_website_links

SAMPLE_HTML = """
<html>
<head><title>Acme Corp</title></head>
<body>
  <h1>Welcome</h1>
  <p>We build things.</p>
  <a href="/about">About</a>
  <a href="https://acme.com/careers">Careers</a>
  <script>ignore me</script>
</body>
</html>
"""


@responses.activate
def test_fetch_website_contents():
    responses.add(
        responses.GET,
        "https://acme.com",
        body=SAMPLE_HTML,
        status=200,
    )
    text = fetch_website_contents("https://acme.com")
    assert "Acme Corp" in text
    assert "We build things" in text
    assert "ignore me" not in text


@responses.activate
def test_fetch_website_links():
    responses.add(
        responses.GET,
        "https://acme.com",
        body=SAMPLE_HTML,
        status=200,
    )
    links = fetch_website_links("https://acme.com")
    assert "/about" in links
    assert "https://acme.com/careers" in links


@responses.activate
def test_fetch_raises_on_http_error():
    responses.add(responses.GET, "https://acme.com", status=404)
    try:
        fetch_website_contents("https://acme.com")
        raised = False
    except Exception:
        raised = True
    assert raised

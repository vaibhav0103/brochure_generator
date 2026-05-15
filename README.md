# Brochure Generator

AI-powered tool that builds a short company brochure from a website. It scrapes the landing page, uses an LLM to pick relevant links (About, Careers, etc.), scrapes those pages, then generates a witty markdown brochure for prospective clients, investors, and recruits.

Supports **Google Gemini** (cloud API) or **Ollama** (local, free).

Ported from the [LLM Engineering](https://github.com/ed-donner/llm_engineering) course Week 1 Day 5 lab.

## Prerequisites

- Python 3.10 or newer
- **Gemini:** a [Google AI Studio API key](https://aistudio.google.com/apikey)
- **Ollama (optional):** [Ollama](https://ollama.com) installed, `ollama serve` running, and a model pulled (e.g. `ollama pull llama3.2`)

## Clone and install

```bash
git clone https://github.com/<your-user>/brochure_generator.git
cd brochure_generator
```

### Option A: uv (recommended)

```bash
uv sync
cp .env.example .env
# Edit .env and set GOOGLE_API_KEY
```

### Option B: pip

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS/Linux
pip install -e .
cp .env.example .env
```

## Configuration

Copy `.env.example` to `.env`. **Never commit `.env` to git.**

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `gemini` | `gemini` or `ollama` |
| `GOOGLE_API_KEY` | — | Required when using Gemini |
| `GEMINI_BASE_URL` | `https://generativelanguage.googleapis.com/v1beta/openai/` | Gemini OpenAI-compatible URL |
| `GEMINI_MODEL` | `gemini-2.5-flash` | Link selection and streaming |
| `GEMINI_MODEL_BROCHURE` | `gemini-2.5-flash-lite` | Non-streaming brochure |
| `OLLAMA_BASE_URL` | `http://localhost:11434/v1` | Ollama OpenAI-compatible URL |
| `OLLAMA_MODEL` | `llama3.2` | Model for all Ollama calls (`ollama pull` first) |

## Run locally

### Gemini (default)

```bash
uv run brochure-gen "HuggingFace" https://huggingface.co
```

### Ollama (local)

```bash
ollama serve          # if not already running
ollama pull llama3.2  # once

uv run brochure-gen "HuggingFace" https://huggingface.co --provider ollama --stream
```

Or set `LLM_PROVIDER=ollama` in `.env` and omit `--provider`.

Stream tokens as they arrive (typewriter effect):

```bash
uv run brochure-gen "HuggingFace" https://huggingface.co --stream
```

Save to a file:

```bash
uv run brochure-gen "Edward Donner" https://edwarddonner.com -o brochure.md
```

Suppress progress logs on stderr:

```bash
uv run brochure-gen "Company" https://example.com --quiet
```

### Smoke test

After configuring `.env`:

```bash
uv run brochure-gen "HuggingFace" https://huggingface.co --stream
```

## How it works

1. Fetch all links from the company URL.
2. Ask the LLM which links matter for a brochure (JSON; structured output on Gemini, prompt-based on Ollama).
3. Scrape the landing page and each selected link (text capped at 2,000 chars per page).
4. Ask the LLM to write a humorous markdown brochure from that content (max 5,000 chars of context).

## Limitations

- Simple HTTP scraping only; JavaScript-heavy sites (e.g. some React apps) may return little or no text.
- Sites protected by CloudFront or similar may return 403 errors.
- Content is truncated per page and for the final prompt to stay within model limits.

## Development

```bash
uv sync --extra dev
uv run pytest
```

## Push to GitHub

From the project root (ensure `.env` is not staged):

```powershell
git init
git add .
git commit -m "Initial brochure generator from LLM Engineering week1 day5"
gh repo create brochure_generator --public --source=. --push
```

Or create an empty repo on GitHub, then:

```bash
git remote add origin https://github.com/<your-user>/brochure_generator.git
git branch -M main
git push -u origin main
```

## License

MIT

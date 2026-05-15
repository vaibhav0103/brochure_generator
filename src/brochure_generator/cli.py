"""Command-line interface for brochure generation."""

import argparse
import sys

from brochure_generator.config import load_llm
from brochure_generator.generator import create_brochure, stream_brochure


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a company brochure from a website (Gemini or Ollama).",
    )
    parser.add_argument("company_name", help="Company display name")
    parser.add_argument("url", help="Company website URL")
    parser.add_argument(
        "--provider",
        "-p",
        choices=["gemini", "ollama"],
        default=None,
        help="LLM backend (default: LLM_PROVIDER env or gemini)",
    )
    parser.add_argument(
        "--stream",
        action="store_true",
        help="Stream brochure text to stdout as it is generated",
    )
    parser.add_argument(
        "-o",
        "--output",
        metavar="PATH",
        help="Write brochure markdown to this file",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress progress messages on stderr",
    )
    args = parser.parse_args()

    try:
        settings, client = load_llm(args.provider)
        if args.stream:
            brochure = stream_brochure(
                client, settings, args.company_name, args.url, quiet=args.quiet
            )
        else:
            brochure = create_brochure(
                client, settings, args.company_name, args.url, quiet=args.quiet
            )
            print(brochure)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(brochure)
        if not args.quiet:
            print(f"Wrote {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()

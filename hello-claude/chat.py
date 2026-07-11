#!/usr/bin/env python3
"""Ask Claude Haiku a question from the command line.

Usage:
    python chat.py "What is the capital of France?"

Requires the ANTHROPIC_API_KEY environment variable to be set.
"""

import os
import sys

import anthropic

MODEL = "claude-haiku-4-5"

SYSTEM_PROMPT = (
    "You are a helpful, friendly assistant. Answer the user's question "
    "clearly and concisely. If you are unsure of something, say so rather "
    "than guessing."
)


def main() -> int:
    # Collect the question from the command-line arguments.
    question = " ".join(sys.argv[1:]).strip()
    if not question:
        print('Usage: python chat.py "your question here"', file=sys.stderr)
        return 2

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print(
            "Error: the ANTHROPIC_API_KEY environment variable is not set.",
            file=sys.stderr,
        )
        return 1

    # The client reads the API key from ANTHROPIC_API_KEY automatically.
    client = anthropic.Anthropic()

    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": question}],
        )
    except anthropic.APIError as exc:
        print(f"API error: {exc}", file=sys.stderr)
        return 1

    # Print the text of the response.
    for block in response.content:
        if block.type == "text":
            print(block.text)

    return 0


if __name__ == "__main__":
    sys.exit(main())

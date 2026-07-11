# hello-claude

A tiny command-line tool that sends a question to Claude Haiku and prints the answer.

## Setup

```bash
cd hello-claude
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-api-key"
```

## Usage

```bash
python chat.py "What is the capital of France?"
```

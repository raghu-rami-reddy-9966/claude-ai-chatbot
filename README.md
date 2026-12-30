# Claude AI Chatbot

## Goal

Build a simple command-line chatbot structure in Python that can talk to the Claude API, and understand how an AI chat app is organized.

## Tools

- Python
- Anthropic Python SDK (`anthropic`)
- Claude API

## Claude API Basics

- You send a list of `messages` (each with a `role` like `user` or `assistant`, and `content`).
- A `system` prompt sets the chatbot's behavior, e.g. "You are a helpful IT support assistant."
- `model` chooses which Claude model to use, and `max_tokens` limits the reply length.
- The API returns a response object; the reply text is in its content blocks.
- Keeping the message history in a list lets the chatbot remember the conversation.

## API Key Safety

> **Never commit a real API key to GitHub.** This project uses a placeholder only.
>
> Set your own key as an environment variable before running:
>
> - Windows (PowerShell): `$env:ANTHROPIC_API_KEY = "your-api-key-here"`
> - Linux/macOS: `export ANTHROPIC_API_KEY="your-api-key-here"`

## Steps

1. Install the SDK: `pip install anthropic`
2. Set the `ANTHROPIC_API_KEY` environment variable (see above).
3. Run the chatbot: `python chatbot.py`
4. Type a message and press Enter. Type `exit` to quit.
5. If no API key is set, the script explains what to do instead of crashing.

## What I Learned

- How a chat loop works: input -> API call -> reply -> repeat
- Roles (`user` / `assistant`) and conversation history
- System prompts shape the assistant's behavior
- Keeping secrets in environment variables, not in code

## File

- `chatbot.py` - simple Claude chatbot structure (placeholder key, no real key included)

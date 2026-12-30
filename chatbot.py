"""Simple Claude AI chatbot structure.

Setup:
    pip install anthropic

Set your API key as an environment variable (never put a real
key in code or commit it to GitHub):
    Windows PowerShell:  $env:ANTHROPIC_API_KEY = "your-api-key-here"
    Linux/macOS:         export ANTHROPIC_API_KEY="your-api-key-here"

Run:
    python chatbot.py
"""

import os

try:
    import anthropic
except ImportError:
    anthropic = None

# Placeholder only - the real key comes from the environment.
API_KEY = os.environ.get("ANTHROPIC_API_KEY", "your-api-key-here")

SYSTEM_PROMPT = "You are a helpful IT support assistant. Keep answers simple."


def chat():
    if anthropic is None:
        print("Please install the SDK first: pip install anthropic")
        return
    if API_KEY == "your-api-key-here":
        print("No API key found. Set ANTHROPIC_API_KEY and try again.")
        print("Example: export ANTHROPIC_API_KEY=\"your-api-key-here\"")
        return

    client = anthropic.Anthropic(api_key=API_KEY)
    messages = []  # conversation history

    print("Claude Chatbot - type 'exit' to quit")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})

        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=500,
            system=SYSTEM_PROMPT,
            messages=messages,
        )
        reply = response.content[0].text
        print(f"Claude: {reply}")

        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    chat()

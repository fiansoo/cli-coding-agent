from email import message
import os
import argparse
from tabnanny import verbose
from dotenv import load_dotenv
from openai import OpenAI

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY is missing from .env")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

messages = [
    {"role": "user", "content": args.user_prompt},
]


def generate_content(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free", messages=messages
    )
    if response.usage is None:
        raise RuntimeError("No usage metadata returned from OpenRouter")
    if args.verbose:
        print("User prompt:", args.user_prompt)
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)

    print("Response:")
    print(response.choices[0].message.content)


def main() -> None:
    generate_content(client, messages)


if __name__ == "__main__":
    main()

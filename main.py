from email import message
import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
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
    input_token_usage = response.usage.prompt_tokens
    output_token_usage = response.usage.completion_tokens
    print("Prompt tokens:", input_token_usage)
    print("Response tokens:", output_token_usage)
    print("Response:")
    print(response.choices[0].message.content)


def main() -> None:
    generate_content(client, messages)


if __name__ == "__main__":
    main()

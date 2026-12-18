import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY is missing from .env")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
        }
    ],
)


def main() -> None:
    if response.usage is None:
        raise RuntimeError("No usage metadata returned from OpenRouter")
    input_token_usage = response.usage.prompt_tokens
    output_token_usage = response.usage.completion_tokens
    print("Prompt tokens:", input_token_usage)
    print("Response tokens:", output_token_usage)
    print("Response:")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()

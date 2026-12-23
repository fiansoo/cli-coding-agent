import os
import sys
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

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
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]


def generate_content(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    if response.usage is None:
        raise RuntimeError("No usage metadata returned from OpenRouter")
    if args.verbose:
        print("User prompt:", args.user_prompt)
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)
    message = response.choices[0].message
    messages.append(message)
    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            if not isinstance(result_message, dict) or "content" not in result_message:
                raise RuntimeError(
                    f'Tool "{tool_call.function.name}" returned a malformed tool message: {result_message!r}'
                )
            content = result_message["content"]
            if not isinstance(content, str) or not content.strip():
                raise RuntimeError(
                    f'Tool "{tool_call.function.name}" returned an empty content payload'
                )
            if args.verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)
        return None
    else:
        return message.content or ""


def main() -> None:
    for _ in range(20):
        final_text = generate_content(client, messages)
        if final_text is not None:
            print(final_text)
            break
    else:
        print("Reached maximum iterations (20) without a final response.")
        sys.exit(1)


if __name__ == "__main__":
    main()

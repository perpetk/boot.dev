import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI


def main():
    print("Hello from ai-agent!")
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")


    if not api_key:
        raise RuntimeError("No API Key found. Please, add a valid API Key.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description='Chatbot')
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": args.user_prompt
            },

        ]
    )

    if response.usage == None:
        raise RuntimeError("Failed API Request.")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print(f"Response:\n{response.choices[0].message.content}")


if __name__ == "__main__":
    main()

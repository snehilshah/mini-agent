import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User Prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

if api_key is None:
    raise ValueError("OPENROUTER_API_KEY environment variable is not set")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

messages: list[ChatCompletionMessageParam] = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

for _ in range(20):
    res = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    if args.verbose and res.usage is not None:
        print(f"Model: {res.model}")
        print(f"Prompt tokens: {res.usage.prompt_tokens}")
        print(f"Response tokens: {res.usage.completion_tokens}")

    message = res.choices[0].message
    messages.append(message)

    if message.tool_calls:
        for tool_call in message.tool_calls:
            if tool_call.type == "function":
                result_message = call_function(tool_call, verbose=args.verbose)
                if not result_message.get("content"):
                    raise ValueError(
                        f"Function {tool_call.function.name} returned empty content"
                    )
                messages.append(result_message)
                if args.verbose:
                    print(f"-> {result_message['content']}")
    elif message.content:
        print(f"Final response:\n{message.content}")
        break
else:
    print("Error: Maximum iterations reached without a final response.")
    sys.exit(1)

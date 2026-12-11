import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions,call_function

def generate_content(client:OpenAI ,messages):
    return client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        )

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key == None:
    raise RuntimeError("api key not found")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

success: bool = False

for _ in range(20):
    # call the model, handle responses, etc.
    response = generate_content(client,messages)

    if response.usage == None:
        raise RuntimeError("Response usage is not defined")

    message = response.choices[0].message
    messages.append(message)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    if message.tool_calls != None:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call,True)
            messages.append(result_message)
            if result_message["content"] == "":
                raise Exception("Function return value has no content")
            if args.verbose:
                print(f"-> {result_message['content']}")
    else:
        print(message.content)
        success = True
        break

if not success:
    print("Failed to finish prompt in 20 iterations")
    exit(1)
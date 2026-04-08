import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import *
from config import model_name

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("no API key found")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]


client = genai.Client(api_key=api_key)

for _ in range(20):
    response = client.models.generate_content(
        model=model_name, 
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if len(response.candidates) > 0:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if response.usage_metadata is None:
        raise RuntimeError("failed API request")
    elif args.verbose:
        print(f"User prompt: {args.user_prompt}\nPrompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")

    func_result_list = []
    if response.function_calls is not None:
        for func_call in response.function_calls:
  

            func_call_result = call_function(func_call, args.verbose)
            if len(func_call_result.parts) < 1:
                raise Exception("empty .parts list")
            if func_call_result.parts[0].function_response is None:
                raise Exception
            if func_call_result.parts[0].function_response.response is None:
                raise Exception
            func_result_list.append(func_call_result.parts[0])
            if args.verbose:
                print(f"-> {func_call_result.parts[0].function_response.response}")
        
    else:
        print("Final response:\n", response.text)
        break

    messages.append(types.Content(role="user", parts=func_result_list))

else:
    print("exited loop without a end response")
    sys.exit(1)

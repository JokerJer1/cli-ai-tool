import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("Api Key not found")
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose",action="store_true",help="Enable verbose output")
    args = parser.parse_args()
    verbose = args.verbose
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):
        response = client.models.generate_content(model = "gemini-2.5-flash", contents = messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt,temperature=0))
        if response.candidates != []:
            for i in response.candidates:
                messages.append(i.content)
        if response.usage_metadata == None:
            raise RuntimeError("Usage metadata unavailable")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        function_results = []
        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=verbose)
                if function_call_result.parts == []:
                    raise Exception("parts empty")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("Parts index is empty")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("Response is empty")
                response_dict = function_call_result.parts[0].function_response.response
                actual_result = response_dict["result"]
                if verbose:
                    print(f"-> {actual_result}")
                function_results.append(function_call_result.parts[0])
        messages.append(types.Content(role="user", parts=function_results))
        #else:
        #print(response.text)
        if not response.function_calls:
            print("Final response:")
            print(response.text)
            return  #break out of the loop

if __name__ == "__main__":
    main()

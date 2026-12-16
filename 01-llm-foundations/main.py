import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if(api_key == None):
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)

user_input = input("What is your question? ")

start = time.perf_counter()

response = client.models.generate_content(
    model='gemini-3.5-flash-lite', contents=user_input
)

end = time.perf_counter()

input_token_count = response.usage_metadata.prompt_token_count
output_token_count = response.usage_metadata.candidates_token_count
total_token_count = input_token_count + output_token_count
latency = end - start
print(response.text)
print(f"Input: {input_token_count} tokens")
print(f"Output: {output_token_count} tokens")
print(f"Total: {total_token_count} tokens")
print(f"Latency: {latency:.2f} seconds")
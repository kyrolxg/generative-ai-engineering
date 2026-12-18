import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if(api_key == None):
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)

temp_input = float(input("Enter the temperature: "))
max_output_tokens = int(input("Enter the max number of tokens: "))

generation_config = types.GenerateContentConfig(
    temperature=temp_input,
    max_output_tokens=max_output_tokens
)

user_input = input("PROMPT: ")

response = client.models.generate_content(
    model='gemini-3.5-flash-lite', 
    contents=user_input,
    config=generation_config
)

print(response.text)


import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

for m in genai.list_models():
  print(f"Model Name: {m.name}")
  print(f"Description: {m.description}")
  print(f"Input Token Limit: {m.input_token_limit}")
  print(f"Output Token Limit: {m.output_token_limit}")
  print("-" * 20)
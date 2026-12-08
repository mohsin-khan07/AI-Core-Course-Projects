import os
from dotenv import load_dotenv
from openai import OpenAI

# load_dotenv()
# api_key = os.getenv("GEMINI_API_KEY")

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

message = "Hello, This is my first message to you. What is your name?"

response = client.chat.completions.create(
    model="gemma4:e4b", messages=[{"role": "user", "content": message}]
)
print(response.choices[0].message.content)

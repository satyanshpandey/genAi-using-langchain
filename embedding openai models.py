import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic


load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")

api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise ValueError("ANTHROPIC_API_KEY is missing. Add it to the .env file.")

model = ChatAnthropic(
    model="claude-haiku-4-5-20251001",
    anthropic_api_key=api_key,
    max_tokens=300,
)

response = model.invoke(
    "Write a good morning quote of the day!"
)

print(response.content)

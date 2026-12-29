from langchain_anthropic import ChatAnthropic

from dotenv import load_dotenv
from os import getenv
load_dotenv() # this will help me to laod my .env files here in this file

api_key = getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise ValueError("ANTHROPIC_API_KEY is missing. Add it to the .env file.")


model = ChatAnthropic(
    model="claude-haiku-4-5-20251001",
    anthropic_api_key=api_key,
    max_tokens=100,
)

response = model.invoke("could you please write an email for congratulations to join Genpac and the package is 25LPA")

if isinstance(response.content, str):
    answer = response.content
else:
    answer = "\n".join(
        block["text"]
        for block in response.content
        if isinstance(block, dict) and "text" in block
    )
print(answer.strip())
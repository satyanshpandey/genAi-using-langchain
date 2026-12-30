from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=".env")

api_key = os.getenv("HUGGINGFACE_API_KEY")
if not api_key:
    raise ValueError("HUGGINGFACE_API_KEY is missing. Add it to the .env file.")

llm = HuggingFaceEndpoint(
    repo_id="microsoft/phi-4",
    task="text-generation",
    huggingfacehub_api_token=api_key,
    max_new_tokens=300,
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("Write a good morning quote of the day!")
print(response.content)
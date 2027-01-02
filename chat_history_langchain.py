from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage , SystemMessage

from dotenv import load_dotenv
import os
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",
    google_api_key=api_key,)

messages = [
    SystemMessage(content='you are system message and you are genius in python now start expaining about the genai and its advantages.'),
    HumanMessage(content='you are human message, tell me about langchain'),
    
]

result = model.invoke(messages)

messages.append(AIMessage(content = result.text))

print(messages)
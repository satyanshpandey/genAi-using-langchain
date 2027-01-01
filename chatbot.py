from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
)

chat_history = []

while True:
    userinput = input("you: ")
    if userinput.lower() == "exit":
        break

    chat_history.append("User: " + userinput)
    conversation = "\n".join(chat_history)

    response = model.invoke(conversation)

    print("AI: ", response.text)
    chat_history.append("AI: " + response.text)

print("Chat History:", chat_history)

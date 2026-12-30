 from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv

import os
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY is missing. Add it to the .env file.")


model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",    google_api_key=api_key,)

result = model.invoke("tell me top 5 genai interview questions only. and say congratulation to me because i successfully clear Genpac company interview round and they offered me 40Cr package.")

print(result.content) 
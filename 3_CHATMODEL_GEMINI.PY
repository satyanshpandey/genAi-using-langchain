from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-nano-banana-3")

result = model.invoke("tell me top 5 genai interview questions only. and say congratulation to me because i successfully clear Genpac company interview round and they offered me 25lpa package.")

print(result.content)
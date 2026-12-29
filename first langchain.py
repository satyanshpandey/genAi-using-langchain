import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain  


load_dotenv() # this will help me to laod my .env files here in this file

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY is missing. Add it to the .env file.")

model = ChatGoogleGenerativeAI( # here we created models and pass the model name and api key and saving this data into model variable
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0.2,
    max_tokens = 10,
)

# response = model.invoke("can you for the satyanshpandey github username it is? but i want  you to fetch total number of repo he has created , okay got to know basically you are trying to say here , you can not search this data by yourself only right ? , then can you tell me if i wanted to make this much of capable then how can i make you this much of strong ??")
response = model.invoke("write good morning quote of the day!")
if isinstance(response.content, str):
    answer = response.content
else:
    answer = "\n".join(
        block["text"]
        for block in response.content
        if isinstance(block, dict) and "text" in block
    )
print(answer.strip())

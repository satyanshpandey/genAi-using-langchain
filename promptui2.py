
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

import streamlit as st



load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
)
st.header("ResearchTool: ")

userinput = st.text_input("Enter you query: ")

if st.button('Summerize'):
    result = model.invoke(userinput)
    st.write(result.text)

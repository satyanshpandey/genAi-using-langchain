import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


# load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")
load_dotenv()

st.title("Google Gemini Chat Model")

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("GOOGLE_API_KEY is missing. Add it to the project's .env file.")
    st.stop()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
)

with st.form("chat_form"):
    user_input = st.text_area("Enter your message:::")
    submitted = st.form_submit_button("Send")

if submitted and user_input.strip():
    with st.spinner("Gemini is responding..."):
        try:
            response = model.invoke(user_input)
            st.write(response.content)
        except Exception as error:
            st.error(f"Gemini request failed: {error}")



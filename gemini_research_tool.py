import os

import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(page_title="Research Tool", page_icon=":material/science:")
st.header("Research Tool")

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY is missing. Add it to a .env file.")
    st.stop()


@st.cache_resource
def load_model():
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0.7,
    )


model = load_model()

paper_input = st.selectbox(
    "Select research paper",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis",
    ],
)

style_input = st.selectbox(
    "Select explanation style",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"],
)

length_input = st.selectbox(
    "Select explanation length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)",
    ],
)

prompt_template = PromptTemplate(
    input_variables=["paper_input", "style_input", "length_input"],
    template="""Please provide a clear explanation of the research paper '{paper_input}'.

Explanation style: {style_input}
Explanation length: {length_input}

Include the paper's main idea, key contributions, methodology, and important limitations.
""",
)

if st.button("Summarize"):
    chain = prompt_template | model

    with st.spinner("Generating summary..."):
        result = chain.invoke(
            {
                "paper_input": paper_input,
                "style_input": style_input,
                "length_input": length_input,
            }
        )

    st.write(result.text)


from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
import streamlit as st

# ---------------- CONFIG ----------------

load_dotenv()

st.set_page_config(
    page_title="Mini AI Chat",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

api_key = os.getenv("GOOGLE_API_KEY")

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #212121;
    color: #ECECEC;
}

/* Hide Streamlit default elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #171717;
    border-right: 1px solid #303030;
}

/* Sidebar buttons */
[data-testid="stSidebar"] button {
    border-radius: 10px;
    background-color: #252525;
    border: 1px solid #383838;
    color: #eeeeee;
}

/* Main content */
.block-container {
    max-width: 850px;
    padding-top: 3rem;
    padding-bottom: 7rem;
}

/* Heading */
.main-heading {
    text-align: center;
    font-size: 30px;
    font-weight: 600;
    color: #ECECEC;
    margin-bottom: 8px;
}

.sub-heading {
    text-align: center;
    color: #999999;
    font-size: 14px;
    margin-bottom: 35px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #2B2B2B;
    border: 1px solid #383838;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 15px;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 18px;
}

[data-testid="stChatInput"] textarea {
    background-color: #303030;
    color: white;
}

/* Buttons */
.stButton button {
    border-radius: 10px;
    height: 42px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🤖 Mini AI")

    st.caption("Your personal AI assistant")

    st.divider()

    if st.button("＋  New Chat", use_container_width=True):

        if st.session_state.messages:
            st.session_state.chat_history.append(
                st.session_state.messages.copy()
            )

        st.session_state.messages = []
        st.rerun()

    st.markdown("### Recent Chats")

    for index, chat in enumerate(
        reversed(st.session_state.chat_history)
    ):

        first_message = next(
            (
                msg["content"]
                for msg in chat
                if msg["role"] == "user"
            ),
            "Previous Chat"
        )

        title = first_message[:25]

        if st.button(
            f"💬 {title}",
            key=f"history_{index}",
            use_container_width=True
        ):
            st.session_state.messages = chat.copy()
            st.rerun()

    st.divider()

    if st.button("🗑 Clear Current Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by Google Gemini")


# ---------------- MAIN UI ----------------

st.markdown(
    '<div class="main-heading">What can I help you with?</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-heading">Ask anything. Explore ideas. Learn something new.</div>',
    unsafe_allow_html=True
)


# ---------------- DISPLAY CHAT ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------

user_input = st.chat_input("Message Mini AI...")

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                result = model.invoke(user_input)

                response = result.content

                if isinstance(response, list):
                    response = "\n".join(
                        str(item.get("text", item))
                        if isinstance(item, dict)
                        else str(item)
                        for item in response
                    )

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")


import os
import uuid

import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

# ==========================================
# 1. CONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="Mini ChatGPT",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="expanded"
)

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY not found. Please check your .env file.")
    st.stop()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0.7
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #212121;
    color: #ececec;
}

/* Hide default Streamlit elements */
#MainMenu, footer, header {
    visibility: hidden;
}

/* Main content width */
.block-container {
    max-width: 900px;
    padding-top: 2rem;
    padding-bottom: 8rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #171717;
    border-right: 1px solid #303030;
}

/* Sidebar content */
[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem;
}

/* Buttons */
.stButton > button {
    background-color: transparent;
    color: #e5e5e5;
    border: 1px solid transparent;
    border-radius: 10px;
    text-align: left;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #303030;
    border-color: #444;
    color: white;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: transparent;
    border: none;
    padding: 14px 10px;
    gap: 14px;
}

/* Chat input */
[data-testid="stChatInput"] {
    background: #303030;
    border: 1px solid #484848;
    border-radius: 24px;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #777;
}

/* Text */
[data-testid="stChatMessageContent"] {
    color: #ececec;
    line-height: 1.7;
}

/* Welcome heading */
.welcome-title {
    text-align: center;
    font-size: 32px;
    font-weight: 600;
    color: #f5f5f5;
    margin-top: 15vh;
    margin-bottom: 30px;
}

/* Sidebar branding */
.brand {
    font-size: 23px;
    font-weight: 650;
    color: #ffffff;
    padding: 8px 4px 20px 4px;
}

/* Caption */
.muted {
    color: #999;
    font-size: 13px;
}

/* Divider */
hr {
    border-color: #333;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SESSION STATE
# ==========================================

if "chats" not in st.session_state:
    first_id = str(uuid.uuid4())

    st.session_state.chats = {
        first_id: {
            "title": "New Chat",
            "messages": []
        }
    }

    st.session_state.active_chat = first_id

if "active_chat" not in st.session_state:
    st.session_state.active_chat = next(
        iter(st.session_state.chats)
    )

# Safety check
if st.session_state.active_chat not in st.session_state.chats:
    st.session_state.active_chat = next(
        iter(st.session_state.chats)
    )

active_id = st.session_state.active_chat
current_chat = st.session_state.chats[active_id]


# ==========================================
# 4. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="brand">✳ Mini ChatGPT</div>',
        unsafe_allow_html=True
    )

    # New chat
    if st.button("＋  New chat", use_container_width=True):

        new_id = str(uuid.uuid4())

        st.session_state.chats[new_id] = {
            "title": "New Chat",
            "messages": []
        }

        st.session_state.active_chat = new_id
        st.rerun()

    st.markdown("---")

    st.markdown("##### Your conversations")

    search = st.text_input(
        "Search chats",
        placeholder="Search your chats...",
        label_visibility="collapsed"
    )

    # Show chats, newest first
    for chat_id, chat in reversed(
        list(st.session_state.chats.items())
    ):

        if search.lower() not in chat["title"].lower():
            continue

        if st.button(
            "💬  " + chat["title"][:28],
            key=f"chat_{chat_id}",
            use_container_width=True
        ):
            st.session_state.active_chat = chat_id
            st.rerun()

    st.markdown("---")

    st.markdown(
        '<div class="muted">Powered by Google Gemini</div>',
        unsafe_allow_html=True
    )

    if st.button("🗑 Delete current chat", use_container_width=True):

        if len(st.session_state.chats) > 1:
            del st.session_state.chats[active_id]

            st.session_state.active_chat = next(
                iter(st.session_state.chats)
            )
        else:
            st.session_state.chats[active_id] = {
                "title": "New Chat",
                "messages": []
            }

        st.rerun()


# ==========================================
# 5. MAIN HEADER
# ==========================================

st.markdown(
    """
    <div style="
        position: relative;
        text-align: right;
        color: #aaa;
        font-size: 13px;
        margin-bottom: 20px;
    ">
        Gemini Flash Lite
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 6. WELCOME SCREEN
# ==========================================

if not current_chat["messages"]:

    st.markdown(
        '<div class="welcome-title">What can I help with?</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style="
            text-align:center;
            color:#999;
            margin-top:-15px;
            margin-bottom:35px;
        ">
            Ask anything. Learn, create and explore.
        </p>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# 7. DISPLAY CHAT HISTORY
# ==========================================

for message in current_chat["messages"]:

    with st.chat_message(
        message["role"],
        avatar="👤" if message["role"] == "user" else "✳️"
    ):
        st.markdown(message["content"])


# ==========================================
# 8. CHAT INPUT
# ==========================================

user_input = st.chat_input(
    "Message Mini ChatGPT..."
)

if user_input:

    # Store user message
    current_chat["messages"].append({
        "role": "user",
        "content": user_input
    })

    # Automatically generate chat title
    if current_chat["title"] == "New Chat":
        current_chat["title"] = user_input[:35]

    # Show user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # Convert conversation into LangChain messages
    conversation = []

    for msg in current_chat["messages"]:
        if msg["role"] == "user":
            conversation.append(
                HumanMessage(content=msg["content"])
            )
        else:
            conversation.append(
                AIMessage(content=msg["content"])
            )

    # Generate response
    with st.chat_message("assistant", avatar="✳️"):

        try:
            with st.spinner("Thinking..."):

                result = model.invoke(conversation)

                response = result.content

                # Handle text and multimodal response blocks
                if isinstance(response, list):
                    response = "\n".join(
                        str(block.get("text", block))
                        if isinstance(block, dict)
                        else str(block)
                        for block in response
                    )

                response = str(response)

            st.markdown(response)

            # Save assistant response
            current_chat["messages"].append({
                "role": "assistant",
                "content": response
            })

        except Exception as e:
            st.error(f"Error generating response: {e}")

    st.rerun()

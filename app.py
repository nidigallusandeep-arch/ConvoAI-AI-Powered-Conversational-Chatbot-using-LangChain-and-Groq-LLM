
import streamlit as st
import os

from pathlib import Path
from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

# --------------------------------
# 1. Streamlit Configuration
# --------------------------------

st.set_page_config(
    page_title="ConvoAI - AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# --------------------------------
# 2. Load Environment Variables
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent

# Load local .env file
load_dotenv(BASE_DIR / ".env", override=True)

# Get API key from environment
API_KEY = os.getenv("GROQ_API_KEY")

# If not found, get from Streamlit Secrets
if not API_KEY:
    try:
        API_KEY = st.secrets.get("GROQ_API_KEY")
    except Exception:
        API_KEY = None

# --------------------------------
# 3. Application UI
# --------------------------------

st.title("🤖 ConvoAI")

st.subheader("AI-Powered Conversational Chatbot")

st.write(
    "Ask anything! I am your AI assistant. "
    "Let's start a conversation."
)

st.divider()

# --------------------------------
# 4. Check API Key
# --------------------------------

if not API_KEY:
    st.error(
        "GROQ_API_KEY is missing. "
        "Add it to your .env file or Streamlit Secrets."
    )
    st.stop()

# --------------------------------
# 5. Initialize Groq Model
# --------------------------------

@st.cache_resource
def load_model(api_key):

    return ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0.3
    )

try:

    model = load_model(API_KEY)

except Exception as e:

    st.error(f"Model initialization error: {e}")
    st.stop()

# --------------------------------
# 6. Create Chat Prompt Template
# --------------------------------

chat_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        "You are a helpful AI tutor and assistant. "
        "Explain concepts clearly using simple English "
        "and practical examples."
    ),

    MessagesPlaceholder(
        variable_name="chat_history"
    ),

    ("human", "{input}")

])

# --------------------------------
# 7. Create LangChain
# --------------------------------

chain = chat_prompt | model

# --------------------------------
# 8. Initialize Session State
# --------------------------------

if "chat_history" not in st.session_state:

    st.session_state.chat_history = []

# --------------------------------
# 9. Sidebar
# --------------------------------

with st.sidebar:

    st.title("⚙️ Settings")

    st.write("ConvoAI Chatbot")

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.chat_history = []

        st.rerun()

    st.divider()

    st.caption("Powered by LangChain and Groq LLM")

# --------------------------------
# 10. Display Chat History
# --------------------------------

for message in st.session_state.chat_history:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):

            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):

            st.write(message.content)

# --------------------------------
# 11. User Input
# --------------------------------

user_input = st.chat_input(
    "Enter your message..."
)

if user_input:

    # Display user message
    with st.chat_message("user"):

        st.write(user_input)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("ConvoAI is thinking..."):

            try:

                response = chain.invoke({

                    "chat_history": st.session_state.chat_history,

                    "input": user_input

                })

                answer = response.content

                st.write(answer)

                # Store user message
                st.session_state.chat_history.append(
                    HumanMessage(content=user_input)
                )

                # Store AI response
                st.session_state.chat_history.append(
                    AIMessage(content=answer)
                )

            except Exception as e:

                st.error(
                    f"Error generating response: {e}"
                )

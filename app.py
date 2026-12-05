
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
# 1. Load Environment Variables
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("GROQ_API_KEY")

# --------------------------------
# 2. Streamlit Configuration
# --------------------------------

st.set_page_config(
    page_title="Conversation AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Conversation AI Chatbot")

st.write("Ask anything! I am your AI tutor.")

st.divider()

# --------------------------------
# 3. Check API Key
# --------------------------------

if not API_KEY:
    st.error(
        "GROQ_API_KEY is missing. "
        "Add it to your .env file or Streamlit Secrets."
    )
    st.stop()

# --------------------------------
# 4. Initialize Groq Model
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
# 5. Create Chat Prompt Template
# --------------------------------

chat_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        "You are a helpful AI tutor. "
        "Explain concepts clearly with simple examples."
    ),

    MessagesPlaceholder(
        variable_name="chat_history"
    ),

    ("human", "{input}")

])

# --------------------------------
# 6. Create Chain
# --------------------------------

chain = chat_prompt | model

# --------------------------------
# 7. Initialize Session State
# --------------------------------

if "chat_history" not in st.session_state:

    st.session_state.chat_history = []

# --------------------------------
# 8. Clear Chat Button
# --------------------------------

if st.button("🗑️ Clear Chat"):

    st.session_state.chat_history = []

    st.rerun()

# --------------------------------
# 9. Display Previous Messages
# --------------------------------

for message in st.session_state.chat_history:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.write(message.content)

# --------------------------------
# 10. User Input
# --------------------------------

user_input = st.chat_input(
    "Enter your message..."
)

if user_input:

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:

                response = chain.invoke({

                    "chat_history": st.session_state.chat_history,

                    "input": user_input

                })

                answer = response.content

                st.write(answer)

                # Store User Message
                st.session_state.chat_history.append(
                    HumanMessage(content=user_input)
                )

                # Store AI Response
                st.session_state.chat_history.append(
                    AIMessage(content=answer)
                )

            except Exception as e:

                st.error(f"Error generating response: {e}")

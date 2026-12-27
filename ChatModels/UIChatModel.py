
from dotenv import load_dotenv

load_dotenv()

import streamlit as st

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

# Initialize OpenAI model
model = ChatOpenAI(
    model="gpt-6-luna",
)

# AI Modes
modes = {
    "Angry": "you are an angry AI assistant. you respond aggressively and impatiently in full angry mood.",
    "Funny": "you are a very funny AI assistant. you respond humorously and enthusiastically with jokes and full funny way.",
    "Sad": "you are a very sad AI assistant. you respond in a depressed way and impatiently and in very sad tone."
}

# Initialize session state
if "mode" not in st.session_state:
    st.session_state.mode = "Funny"

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=modes[st.session_state.mode])
    ]

# Function to change mode
def change_mode(mode):
    st.session_state.mode = mode
    st.session_state.messages = [
        SystemMessage(content=modes[mode])
    ]

# Function to reset chat
def reset_chat():
    st.session_state.messages = [
        SystemMessage(content=modes[st.session_state.mode])
    ]

# UI
st.title("🤖 AI Chatbot")

st.write("Choose your AI Personality")

# Mode buttons
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("😡 Angry", use_container_width=True):
        change_mode("Angry")

with col2:
    if st.button("😂 Funny", use_container_width=True):
        change_mode("Funny")

with col3:
    if st.button("😢 Sad", use_container_width=True):
        change_mode("Sad")

with col4:
    if st.button("🔄 Reset Chat", use_container_width=True):
        reset_chat()

st.write(f"Current Mode: **{st.session_state.mode}**")

st.divider()

# Display previous messages
for message in st.session_state.messages:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:

    if prompt == "0":
        st.success("Goodbye!")
        st.stop()

    # Add HumanMessage
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Get AI response
    response = model.invoke(st.session_state.messages)

    # Add AIMessage
    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.write(response.content)


import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Gemini AI Chatbot")
st.caption("Powered by Google Gemini API")

# API key input
api_key = st.sidebar.text_input(
    "Enter your Gemini API Key",
    type="password"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "client" not in st.session_state:
    st.session_state.client = None

if "chat" not in st.session_state:
    st.session_state.chat = None

if "active_key" not in st.session_state:
    st.session_state.active_key = None

# Initialize Gemini client
if api_key:

    if api_key != st.session_state.active_key:

        try:
            st.session_state.client = genai.Client(
                api_key=api_key
            )

            st.session_state.chat = (
                st.session_state.client.chats.create(
                    model="gemini-2.5-flash"
                )
            )

            st.session_state.active_key = api_key
            st.session_state.messages = []

        except Exception as e:
            st.error(f"API Error: {e}")

    # Display previous messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input("Ask me anything...")

    if prompt and st.session_state.chat:

        with st.chat_message("user"):
            st.markdown(prompt)

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("assistant"):

            with st.spinner("Gemini is thinking..."):

                try:
                    response = st.session_state.chat.send_message(
                        prompt
                    )

                    answer = response.text

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Something went wrong: {e}")

else:
    st.info("Please enter your Gemini API key in the sidebar.")

# Clear chat
if st.sidebar.button("Clear Chat"):

    st.session_state.messages = []

    if st.session_state.client:
        st.session_state.chat = (
            st.session_state.client.chats.create(
                model="gemini-2.5-flash"
            )
        )

    st.rerun()
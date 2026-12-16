import streamlit as st
from google import genai

st.title("Mera Gemini Chatbot")
if st.button("🗑️ Naya Chat"):
    st.session_state.pop("chat", None)
    st.session_state.pop("history", None)

if "chat" not in st.session_state:
    st.session_state.client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    st.session_state.chat = st.session_state.client.chats.create(model="gemini-3.5-flash-lite")
    st.session_state.history = []

for role, text in st.session_state.history:
    st.chat_message(role).write(text)

if msg := st.chat_input("Kuch poochho..."):
    st.chat_message("user").write(msg)
    try:
        stream = st.session_state.chat.send_message_stream(msg)
                reply = st.chat_message("assistant").write_stream(c.text or "" for c in stream)
        st.session_state.history += [("user", msg), ("assistant", reply)]
    except Exception as e:
        st.error(f"Error: {e}")

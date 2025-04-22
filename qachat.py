import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("🚫 API key not found. Please set GOOGLE_API_KEY in your .env file.")
    st.stop()

# Configure Generative AI
genai.configure(api_key=api_key)

# Initialize the model
model = genai.GenerativeModel(model_name="gemini-2.0-flash")

# Streamlit app setup
st.set_page_config(page_title="Gemini Chatbot", layout="centered")
st.title("🧠 Gemini Chatbot")
st.markdown("Chat with Google's Gemini model!")

# Initialize chat history
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])

# User input
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("💬 You:", placeholder="Ask me anything...")
    submitted = st.form_submit_button("Send")

# Display chat history
for message in st.session_state.chat.history:
    role = "👤 You" if message.role == "user" else "🤖 Gemini"
    st.markdown(f"**{role}:** {message.parts[0].text}")

# Handle user input
if submitted and user_input:
    try:
        st.session_state.chat.send_message(user_input)
        st.rerun()
    except Exception as e:
        st.error(f"❌ Error: {e}")

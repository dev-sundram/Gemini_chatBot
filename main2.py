import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as gen_ai

# Load environment variables
load_dotenv()

# Configure Streamlit page settings
st.set_page_config(
    page_title="Chat with pro to relax!",
    page_icon=":brain:",  # Favicon emoji
    layout="centered",
)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Set up Google Gemini-Pro AI model
gen_ai.configure(api_key=GOOGLE_API_KEY)
model = gen_ai.GenerativeModel('gemini-2.0-flash')


# Function to translate roles between Gemini-Pro and Streamlit terminology
def translate_role_for_streamlit(user_role):
    if user_role == "model":
        return "assistant"
    else:
        return user_role


# Function to detect distress or suicidal thoughts in user input
def detect_distress(message):
    distress_keywords = [
        "I want to do suicide ", "kill myself", "end my life", "can't go on",
        "worthless", "hopeless", "alone", "no reason to live"
    ]
    message_lower = message.lower()
    for keyword in distress_keywords:
        if keyword in message_lower:
            return True
    return False


# Initialize chat session if not already present
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])


# Display the chatbot's title
st.title("🤖 chat to relax  - ChatBot")

# Display the chat history
for message in st.session_state.chat_session.history:
    with st.chat_message(translate_role_for_streamlit(message.role)):
        st.markdown(message.parts[0].text)

# Input field for user's message
user_prompt = st.chat_input("Ask Gemini-Pro...")
if user_prompt:
    # Add user's message to chat and display it
    st.chat_message("user").markdown(user_prompt)

    # Check if message shows distress or suicidal thoughts
    if detect_distress(user_prompt):
        with st.chat_message("assistant"):
            st.markdown("""
            **It seems like you're going through a tough time. Please know you're not alone. Here are some resources that can help you:**
            
            - **National Suicide Prevention Helpline (India): 9152987821**
            - **AASRA (Mental Health Support in India): 91-22-27546669 / 91-22-27546667**
            - **iCall (Tata Institute of Social Sciences): 9152987821**
            
            You can also reach out to a counselor or a trusted person. Seeking help is a sign of strength.
            """)
    else:
        # Send user's message to Gemini-Pro and get the response
        gemini_response = st.session_state.chat_session.send_message(user_prompt)

        # Display Gemini-Pro's response
        with st.chat_message("assistant"):
            st.markdown(str(gemini_response.text))


# app.py

import streamlit as st
from PIL import Image
from image_chatbot import ImageChatbot
import io

# --- Page Configuration ---
st.set_page_config(
    page_title="Conversational Image Chatbot",
    page_icon="🤖",
    layout="wide"
)

# --- App Title ---
st.title("🖼️ Conversational Image Chatbot 🤖")
st.markdown("""
Welcome! Upload an image and ask me anything about it.
I can remember our conversation to answer follow-up questions.
""")

# --- State Management ---
# Use st.cache_resource to load the model only once.
@st.cache_resource
def load_chatbot_model():
    """Loads and caches the chatbot model."""
    return ImageChatbot()

chatbot = load_chatbot_model()

# Initialize session state for messages and image status
if "messages" not in st.session_state:
    st.session_state.messages = []
if "image_uploaded" not in st.session_state:
    st.session_state.image_uploaded = False

# --- Sidebar for Image Upload and Controls ---
with st.sidebar:
    st.header("Controls")
    uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

    if uploaded_file is not None:
        # When a new image is uploaded, process it
        if st.session_state.get("last_uploaded_file") != uploaded_file.name:
            st.session_state.last_uploaded_file = uploaded_file.name
            
            # Display the uploaded image
            image = Image.open(uploaded_file)
            # --- THIS IS THE CORRECTED LINE ---
            st.image(image, caption="Uploaded Image", use_container_width=True) 
            
            # Load the image into the chatbot and reset conversation
            chatbot.load_new_image(image)
            st.session_state.messages = [{"role": "assistant", "content": "Image loaded! What would you like to know about it?"}]
            st.session_state.image_uploaded = True

# --- Main Chat Interface ---
st.header("Chat History")

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
prompt = st.chat_input("Ask a question about the image...")

if prompt:
    if not st.session_state.image_uploaded:
        st.warning("Please upload an image first before asking questions.")
    else:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message in chat message container
        with st.chat_message("user"):
            st.markdown(prompt)
            
        # Get assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = chatbot.answer_question(prompt)
                st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
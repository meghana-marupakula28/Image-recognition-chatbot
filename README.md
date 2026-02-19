# Conversational Image Chatbot

This project is a web-based chatbot that can answer questions about an uploaded image. It leverages a pre-trained Vision-Language Model (VLM) from Hugging Face to understand image content and maintain a conversational context.

## Features

- **Interactive UI**: A simple and clean web interface built with Streamlit.
- **Visual Question Answering**: Upload an image and ask questions about it.
- **Conversational Memory**: The chatbot remembers the previous turns of the conversation.
- **Modular Code**: The application logic is separated from the chatbot's core functionality.

## Technology Stack

- **Python 3.8+**
- **Model**: `Salesforce/blip-vqa-base` from Hugging Face Transformers
- **Libraries**:
  - `torch` & `torchvision`: For deep learning and model operations.
  - `transformers`: To easily download and use pre-trained models.
  - `Pillow`: For image manipulation.
  - `streamlit`: For creating the interactive web application.

## Setup and Installation

1.  **Clone the repository or download the files.**

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```


## How to Run the Application

1.  Make sure you are in the project's root directory and your virtual environment is activated.

2.  Run the Streamlit application from your terminal:
    ```bash
    streamlit run app.py
    ```

3.  Your web browser should automatically open with the application running. If not, navigate to the local URL provided in the terminal (usually `http://localhost:8501`).

## How to Use

1.  Use the sidebar to upload an image file (PNG, JPG, or JPEG).
2.  Once the image is loaded, a confirmation message will appear in the chat.
3.  Type your question in the input box at the bottom of the screen and press Enter.
4.  The chatbot's response will appear in the chat history. You can ask follow-up questions.
5.  To start a new conversation, simply upload a new image.
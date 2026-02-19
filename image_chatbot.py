# image_chatbot.py

import torch
from PIL import Image
from transformers import BlipForQuestionAnswering, BlipProcessor

class ImageChatbot:
    """
    A conversational chatbot that can answer questions about an image.
    It uses the BLIP model for Visual Question Answering and maintains
    a simple conversational history.
    """
    def __init__(self, model_id="Salesforce/blip-vqa-base"):
        """
        Initializes the chatbot by loading the pre-trained model and processor.
        
        Args:
            model_id (str): The Hugging Face model identifier.
        """
        print("Initializing the chatbot...")
        # Check for CUDA availability
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Using device: {self.device}")

        # Load the model and processor from Hugging Face
        self.model = BlipForQuestionAnswering.from_pretrained(model_id).to(self.device)
        self.processor = BlipProcessor.from_pretrained(model_id)
        
        # Initialize conversation state
        self.image = None
        self.chat_history = []
        print("Chatbot initialized successfully.")

    def load_new_image(self, image_source):
        """
        Loads a new image and resets the conversation history.

        Args:
            image_source (str or PIL.Image.Image): The file path to the image or a PIL Image object.
        """
        try:
            if isinstance(image_source, str):
                self.image = Image.open(image_source).convert("RGB")
            else:
                self.image = image_source.convert("RGB")
            
            # Reset conversation history for the new image
            self.chat_history = []
            print("New image loaded and conversation history reset.")
            return True
        except Exception as e:
            print(f"Error loading image: {e}")
            return False

    # image_chatbot.py

# ... (rest of the class is the same)

    def answer_question(self, question: str) -> str:
        """
        Answers a question based on the current image and conversation history.

        Args:
            question (str): The user's question.

        Returns:
            str: The model's answer.
        """
        if self.image is None:
            return "Please upload an image first."

        # --- Context Management ---
        contextual_question = ""
        for q, a in self.chat_history:
            contextual_question += f"Question: {q} Answer: {a} "
        
        contextual_question += f"Question: {question}"

        # --- Model Inference ---
        # Prepare inputs for the model
        inputs = self.processor(
            images=self.image,
            text=contextual_question,
            return_tensors="pt"
        ).to(self.device)

        # --- THIS IS THE MODIFIED PART ---
        # Generate the answer with parameters to encourage longer responses
        try:
            generated_ids = self.model.generate(
                **inputs, 
                max_new_tokens=50,          # The maximum length of the answer
                min_new_tokens=8,           # Force the answer to be at least this long
                repetition_penalty=2.5      # Penalize word repetition to encourage variety
            )
            answer = self.processor.decode(generated_ids[0], skip_special_tokens=True).strip()
            
            # Update chat history
            self.chat_history.append((question, answer))
            
            return answer
        except Exception as e:
            print(f"Error during model inference: {e}")
            return "Sorry, I encountered an error while generating an answer."
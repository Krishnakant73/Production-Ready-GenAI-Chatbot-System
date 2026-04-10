import google.generativeai as genai
from config.settings import GEMINI_MODEL
from utils.logger import get_logger


# Logger Setup

logger = get_logger(__name__)


class GeminiService:
    """
    Gemini API Service Layer
    Handles:
    - Text responses
    - Multimodal image responses
    - Safe initialization using runtime API key
    """

    def __init__(self, api_key=None):
        self.api_key = api_key
        self.model = None

        if self.api_key:
            self._initialize_model()

    
    # Initialize Gemini model
    
    def _initialize_model(self):
        try:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel(GEMINI_MODEL)
            logger.info("Gemini model initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Gemini model: {str(e)}")
            self.model = None

    
    # Check if model is ready
    
    def is_ready(self):
        return self.model is not None

    
    # Trim history for safe context size
    
    def _trim_history(self, history, limit=8):
        if not history:
            return []
        return history[-limit:]

    
    # Extract text safely from Gemini response
    
    def _extract_response_text(self, response):
        try:
            if hasattr(response, "text") and response.text:
                return response.text.strip()

            if hasattr(response, "candidates") and response.candidates:
                parts = response.candidates[0].content.parts
                return "".join(
                    part.text for part in parts if hasattr(part, "text")
                ).strip()

            return " No response content received from Gemini."

        except Exception as e:
            logger.error(f"Error extracting Gemini response: {str(e)}")
            return " Failed to process Gemini response."

    
    # Generate text response
    
    def generate_text_response(self, prompt, history=None):
        if not self.is_ready():
            return " Gemini API key is missing. Please add your API key from the sidebar."

        try:
            logger.info("Generating text response from Gemini")

            trimmed_history = self._trim_history(history)

            if trimmed_history:
                chat = self.model.start_chat(history=trimmed_history)
                response = chat.send_message(prompt)
            else:
                response = self.model.generate_content(prompt)

            output = self._extract_response_text(response)

            logger.info("Text response generated successfully")
            return output

        except Exception as e:
            logger.error(f"Gemini text generation failed: {str(e)}")
            return " Sorry, I couldn't generate a response right now. Please try again."

    
    # Generate multimodal response (image + prompt)
    
    def generate_multimodal_response(self, prompt, file_bytes, mime_type="image/png"):
        if not self.is_ready():
            return " Gemini API key is missing. Please add your API key from the sidebar."

        try:
            logger.info("Generating multimodal response from Gemini")

            file_part = {
                "mime_type": mime_type,
                "data": file_bytes
            }

            response = self.model.generate_content([prompt, file_part])

            output = self._extract_response_text(response)

            logger.info("Multimodal response generated successfully")
            return output

        except Exception as e:
            logger.error(f"Gemini multimodal generation failed: {str(e)}")
            return " Sorry, I couldn't analyze the uploaded image right now. Please try again."
from django.apps import AppConfig
import torch
from transformers import BartForConditionalGeneration, BartTokenizer

class SummarizerAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'summarizer_app'

    def ready(self):
        # Load the model and tokenizer when the app is ready
        self.load_model()

    def load_model(self):
        """Load the BART model and tokenizer for offline summarization"""
        try:
            # Check if CUDA is available and use it, otherwise use CPU
            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            
            # Load model and tokenizer
            model = BartForConditionalGeneration.from_pretrained("facebook/bart-large-cnn")
            tokenizer = BartTokenizer.from_pretrained("facebook/bart-large-cnn")
            
            # Move model to appropriate device
            model = model.to(device)
            
            # Store in app config for access throughout the app
            self.model = model
            self.tokenizer = tokenizer
            self.device = device
            
            print(f"Model loaded successfully on {device}")
        except Exception as e:
            print(f"Error loading model: {e}")
            # Fallback to None if model fails to load
            self.model = None
            self.tokenizer = None
            self.device = None
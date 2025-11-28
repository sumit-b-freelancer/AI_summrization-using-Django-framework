import torch
from django.apps import apps
from typing import List

class AIHandler:
    """Handles AI summarization logic using the BART model"""
    
    def __init__(self):
        # Get the model from the app config
        app_config = apps.get_app_config('summarizer_app')
        self.model = app_config.model
        self.tokenizer = app_config.tokenizer
        self.device = app_config.device
        
    def chunk_text(self, text: str, max_chunk_size: int = 1500) -> List[str]:
        """
        Split text into chunks of specified size.
        Tries to split on sentence boundaries when possible.
        Reduced chunk size for better accuracy.
        """
        if len(text) <= max_chunk_size:
            return [text]
            
        chunks = []
        sentences = text.split('. ')
        current_chunk = ""
        
        for sentence in sentences:
            # Add period back if it's not the last sentence
            if sentence != sentences[-1]:
                sentence += ". "
                
            # Check if adding this sentence would exceed the chunk size
            if len(current_chunk) + len(sentence) > max_chunk_size:
                # If current chunk is not empty, save it and start a new one
                if current_chunk:
                    chunks.append(current_chunk.strip())
                    current_chunk = sentence
                else:
                    # If the sentence itself is longer than max_chunk_size, split it
                    while len(sentence) > max_chunk_size:
                        chunks.append(sentence[:max_chunk_size])
                        sentence = sentence[max_chunk_size:]
                    current_chunk = sentence
            else:
                current_chunk += sentence
                
        # Don't forget the last chunk
        if current_chunk:
            chunks.append(current_chunk.strip())
            
        return chunks
    
    def summarize_chunk(self, chunk: str) -> str:
        """
        Summarize a single chunk of text using the BART model
        Improved parameters for better accuracy
        """
        if not self.model or not self.tokenizer:
            raise Exception("Model not loaded")
            
        # Tokenize the input text
        inputs = self.tokenizer.encode(
            "summarize: " + chunk,
            return_tensors="pt",
            max_length=1024,
            truncation=True
        ).to(self.device)
        
        # Generate summary with improved parameters for better accuracy
        summary_ids = self.model.generate(
            inputs,
            max_length=250,          # Increased max length for better detail
            min_length=80,           # Increased min length for better detail
            length_penalty=2.0,
            num_beams=8,             # Increased beams for better quality
            early_stopping=True,
            no_repeat_ngram_size=3,  # Prevent repetition
            temperature=0.8,         # Control randomness
            do_sample=True,          # Use sampling for more diverse output
            top_k=50,                # Top-K sampling
            top_p=0.95,              # Nucleus sampling
            repetition_penalty=1.2   # Penalize repetition
        )
        
        # Decode the summary
        summary = self.tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        return summary
    
    def summarize_text(self, text: str) -> str:
        """
        Summarize text of any length by chunking it first
        Enhanced approach for better overall summary quality
        """
        if not text or len(text.strip()) == 0:
            return "No text provided for summarization."
        
        # For short texts, summarize directly
        if len(text) <= 1500:
            return self.summarize_chunk(text)
        
        # Split text into chunks
        chunks = self.chunk_text(text, max_chunk_size=1500)
        
        # Summarize each chunk
        summaries = []
        for i, chunk in enumerate(chunks):
            if chunk.strip():  # Only process non-empty chunks
                summary = self.summarize_chunk(chunk)
                summaries.append(summary)
        
        # If we have multiple chunks, create a meta-summary
        if len(summaries) > 1:
            # Combine summaries with separators
            combined_text = " ".join([f"Section {i+1}: {summary}" for i, summary in enumerate(summaries)])
            
            # If combined text is still long, chunk it again
            if len(combined_text) > 1500:
                final_chunks = self.chunk_text(combined_text, max_chunk_size=1500)
                final_summaries = []
                for chunk in final_chunks:
                    final_summaries.append(self.summarize_chunk(chunk))
                final_summary = " ".join(final_summaries)
            else:
                final_summary = self.summarize_chunk(combined_text)
        else:
            final_summary = summaries[0] if summaries else "Unable to generate summary."
            
        return final_summary
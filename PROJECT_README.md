# Offline AI Summarizer - Django Project

A Django web application that summarizes text, documents, and YouTube videos using AI models running locally (offline).

## Features

- **Offline Operation**: Runs entirely locally without internet connectivity after initial setup
- **Multiple Input Methods**:
  - Plain text input
  - PDF and DOCX document uploads
  - YouTube video URL processing
- **AI-Powered Summarization**: Uses Facebook's BART-Large-CNN model for high-quality summarization
- **Optimized for Limited Hardware**: Designed to work with 4GB VRAM GPUs or CPU-only systems

## Requirements

- Python 3.8+
- Django 5.x
- PyTorch with CUDA support (optional, for GPU acceleration)
- 4GB+ RAM recommended

## Installation

1. Clone or download this repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   ```bash
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

4. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

5. Run Django migrations:
   ```bash
   python manage.py migrate
   ```

## Usage

1. Start the development server:
   ```bash
   python manage.py runserver
   ```

2. Open your browser and navigate to `http://127.0.0.1:8000`

3. Use one of the three input methods:
   - **Text Tab**: Paste or type text directly
   - **File Tab**: Upload a PDF or DOCX document
   - **YouTube Tab**: Enter a YouTube video URL

4. Click the "Summarize" button and wait for the AI to process your input

## Technical Details

- **AI Model**: facebook/bart-large-cnn from Hugging Face Transformers
- **Model Loading**: Done once at application startup in `apps.py`
- **Text Processing**: Automatically chunks long texts for processing
- **Hardware Optimization**: Automatically uses CUDA if available, falls back to CPU

## Directory Structure

```
ai_summarizer_project/
├── media/                  # Uploaded files storage
├── summarizer_app/
│   ├── services/           # Business logic
│   │   ├── ai_handler.py   # AI model and chunking logic
│   │   ├── youtube_handler.py  # YouTube transcript extraction
│   │   └── document_parser.py  # PDF/DOCX parsing
│   ├── templates/
│   │   └── summarizer/
│   │       └── index.html  # Main UI
│   ├── apps.py             # App configuration and model loading
│   └── views.py            # Request handlers
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Notes

- The first run will download the AI model (approximately 1.6GB). Subsequent runs will load from cache.
- Large documents or very long texts may take several minutes to process.
- YouTube transcription depends on caption availability in the video.
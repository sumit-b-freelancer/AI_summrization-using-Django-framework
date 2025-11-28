import os
from pypdf import PdfReader
from docx import Document

class DocumentParser:
    """Handles parsing of PDF and DOCX documents"""
    
    @staticmethod
    def parse_pdf(file_path: str) -> str:
        """
        Extract text from PDF file
        """
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
        except Exception as e:
            raise Exception(f"Failed to parse PDF: {str(e)}")
    
    @staticmethod
    def parse_docx(file_path: str) -> str:
        """
        Extract text from DOCX file
        """
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            raise Exception(f"Failed to parse DOCX: {str(e)}")
    
    @staticmethod
    def parse_document(file_path: str) -> str:
        """
        Parse document based on file extension
        """
        _, ext = os.path.splitext(file_path)
        
        if ext.lower() == '.pdf':
            return DocumentParser.parse_pdf(file_path)
        elif ext.lower() == '.docx':
            return DocumentParser.parse_docx(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")
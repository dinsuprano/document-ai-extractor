"""
Document processing utilities for extracting text from various file formats
"""
import os
import logging
from typing import Optional
import PyPDF2
import docx
from pathlib import Path

logger = logging.getLogger(__name__)

class DocumentProcessor:
    """Handles document text extraction from various file formats"""
    
    def __init__(self):
        self.allowed_extensions = {'pdf', 'docx', 'txt', 'doc'}
    
    def allowed_file(self, filename: str) -> bool:
        """Check if the file extension is allowed"""
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in self.allowed_extensions
    
    def extract_text(self, filepath: str) -> str:
        """Extract text from a document based on its file extension"""
        try:
            file_extension = Path(filepath).suffix.lower()
            
            if file_extension == '.pdf':
                return self._extract_from_pdf(filepath)
            elif file_extension in ['.docx', '.doc']:
                return self._extract_from_docx(filepath)
            elif file_extension == '.txt':
                return self._extract_from_txt(filepath)
            else:
                raise ValueError(f"Unsupported file type: {file_extension}")
                
        except Exception as e:
            logger.error(f"Error extracting text from {filepath}: {str(e)}")
            raise
    
    def _extract_from_pdf(self, filepath: str) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            logger.error(f"Error reading PDF file: {str(e)}")
            raise
    
    def _extract_from_docx(self, filepath: str) -> str:
        """Extract text from DOCX file"""
        try:
            doc = docx.Document(filepath)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            logger.error(f"Error reading DOCX file: {str(e)}")
            raise
    
    def _extract_from_txt(self, filepath: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                return file.read().strip()
        except UnicodeDecodeError:
            # Try with different encoding if UTF-8 fails
            try:
                with open(filepath, 'r', encoding='latin-1') as file:
                    return file.read().strip()
            except Exception as e:
                logger.error(f"Error reading TXT file: {str(e)}")
                raise
        except Exception as e:
            logger.error(f"Error reading TXT file: {str(e)}")
            raise
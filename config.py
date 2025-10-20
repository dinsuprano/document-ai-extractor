"""
Configuration settings for the Document AI Extractor application
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # Flask configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # File upload configuration
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER') or 'uploads'
    MAX_CONTENT_LENGTH = int(os.environ.get('MAX_CONTENT_LENGTH', 16 * 1024 * 1024))  # 16MB default
    
    # OpenAI configuration
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    OPENAI_MODEL = os.environ.get('OPENAI_MODEL') or 'deepseek-chat'
    OPENAI_BASE_URL = os.environ.get('OPENAI_BASE_URL') or 'https://api.deepseek.com'
    
    # Allowed file extensions
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt', 'doc'}
    
    # AI Processing configuration
    MAX_TEXT_LENGTH = int(os.environ.get('MAX_TEXT_LENGTH', 10000))  # Max characters to send to AI
    AI_TIMEOUT = int(os.environ.get('AI_TIMEOUT', 30))  # Timeout in seconds
#!/usr/bin/env python3
"""
Test script to verify that the Document AI Extractor is set up correctly
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test that all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import flask
        print(f"✅ Flask {flask.__version__}")
    except ImportError as e:
        print(f"❌ Flask import failed: {e}")
        return False
    
    try:
        import openai
        print(f"✅ OpenAI {openai.__version__}")
    except ImportError as e:
        print(f"❌ OpenAI import failed: {e}")
        return False
    
    try:
        import PyPDF2
        print(f"✅ PyPDF2")
    except ImportError as e:
        print(f"❌ PyPDF2 import failed: {e}")
        return False
    
    try:
        import docx
        print(f"✅ python-docx")
    except ImportError as e:
        print(f"❌ python-docx import failed: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print(f"✅ python-dotenv")
    except ImportError as e:
        print(f"❌ python-dotenv import failed: {e}")
        return False
    
    return True

def test_environment():
    """Test environment configuration"""
    print("\n🔧 Testing environment...")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        print("✅ .env file found")
    else:
        print("❌ .env file not found. Please copy .env.example to .env")
        return False
    
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()
    
    # Check OpenAI API key
    api_key = os.getenv('OPENAI_API_KEY')
    if api_key and api_key != 'your-openai-api-key-here':
        print("✅ OpenAI API key configured")
    else:
        print("❌ OpenAI API key not configured in .env file")
        return False
    
    # Check upload directory
    upload_dir = os.getenv('UPLOAD_FOLDER', 'uploads')
    if os.path.exists(upload_dir):
        print(f"✅ Upload directory '{upload_dir}' exists")
    else:
        print(f"❌ Upload directory '{upload_dir}' not found")
        return False
    
    return True

def test_app_modules():
    """Test that our application modules can be imported"""
    print("\n📦 Testing application modules...")
    
    try:
        from config import Config
        print("✅ config.py imported successfully")
    except ImportError as e:
        print(f"❌ config.py import failed: {e}")
        return False
    
    try:
        from document_processor import DocumentProcessor
        print("✅ document_processor.py imported successfully")
    except ImportError as e:
        print(f"❌ document_processor.py import failed: {e}")
        return False
    
    try:
        from ai_extractor import AIExtractor
        print("✅ ai_extractor.py imported successfully")
    except ImportError as e:
        print(f"❌ ai_extractor.py import failed: {e}")
        return False
    
    return True

def test_openai_connection():
    """Test OpenAI API connection (optional)"""
    print("\n🌐 Testing OpenAI connection...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key or api_key == 'your-openai-api-key-here':
        print("⚠️  OpenAI API key not configured, skipping connection test")
        return True
    
    try:
        import openai
        client = openai.OpenAI(api_key=api_key)
        
        # Test with a simple completion
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=5
        )
        print("✅ OpenAI API connection successful")
        return True
    except Exception as e:
        print(f"❌ OpenAI API connection failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🔧 Document AI Extractor - Setup Verification")
    print("=" * 50)
    
    all_passed = True
    
    all_passed &= test_imports()
    all_passed &= test_environment()
    all_passed &= test_app_modules()
    
    # Optional OpenAI test
    openai_test = test_openai_connection()
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 All critical tests passed!")
        if openai_test:
            print("🚀 Your setup is ready to go!")
        else:
            print("⚠️  OpenAI connection test failed, but basic setup is complete.")
            print("   Please check your API key and try running the app.")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)
    
    print("\n📝 Next steps:")
    print("1. Make sure your OpenAI API key is set in .env")
    print("2. Run: python app.py")
    print("3. Open: http://localhost:5000")

if __name__ == "__main__":
    main()
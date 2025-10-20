#!/usr/bin/env python3
"""
Test script to check available DeepSeek models
"""

import openai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def test_deepseek_models():
    """Test DeepSeek API and list available models"""
    try:
        client = openai.OpenAI(
            api_key=os.getenv('OPENAI_API_KEY'),
            base_url=os.getenv('OPENAI_BASE_URL', 'https://api.deepseek.com')
        )
        
        print("🔍 Testing DeepSeek API connection...")
        print(f"📡 Base URL: {os.getenv('OPENAI_BASE_URL')}")
        print(f"🔑 API Key: {os.getenv('OPENAI_API_KEY')[:20]}...")
        
        # Try to list models
        print("\n📋 Attempting to list available models...")
        try:
            models = client.models.list()
            print("✅ Available models:")
            for model in models.data:
                print(f"  - {model.id}")
        except Exception as e:
            print(f"❌ Could not list models: {e}")
        
        # Test common DeepSeek model names
        test_models = [
            "deepseek-chat",
            "deepseek-coder",
            "deepseek-v2",
            "deepseek-v2.5",
            "deepseek-reasoning"
        ]
        
        print(f"\n🧪 Testing common model names...")
        
        for model_name in test_models:
            try:
                print(f"\n🔄 Testing model: {model_name}")
                response = client.chat.completions.create(
                    model=model_name,
                    messages=[{"role": "user", "content": "Hello, can you respond with just 'Hi'?"}],
                    max_tokens=5,
                    temperature=0
                )
                print(f"✅ {model_name} - Working! Response: {response.choices[0].message.content}")
                return model_name  # Return the first working model
            except Exception as e:
                print(f"❌ {model_name} - Failed: {e}")
        
        print("\n⚠️  No working models found. Please check:")
        print("1. Your DeepSeek API key is correct")
        print("2. Your account has credits/quota")
        print("3. The base URL is correct: https://api.deepseek.com")
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return None

if __name__ == "__main__":
    print("🤖 DeepSeek API Test")
    print("=" * 50)
    working_model = test_deepseek_models()
    
    if working_model:
        print(f"\n🎉 Success! Use this model: {working_model}")
        print(f"💡 Update your .env file:")
        print(f"OPENAI_MODEL={working_model}")
    else:
        print("\n❌ No working models found. Please check your DeepSeek setup.")
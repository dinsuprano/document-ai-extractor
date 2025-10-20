#!/bin/bash

# Document AI Extractor - Run Script
# This script activates the virtual environment and runs the application

echo "🚀 Starting Document AI Extractor..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "❌ .env file not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment and run the app
source venv/bin/activate
echo "✅ Virtual environment activated"
echo "🌐 Starting Flask application..."
echo "📡 Server will be available at: http://localhost:5000"
echo "⏹️  Press Ctrl+C to stop the server"
echo ""

python app.py
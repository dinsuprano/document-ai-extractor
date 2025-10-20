"""
Document AI Extractor - Main Flask Application
A web-based system for extracting information from documents using OpenAI
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import os
from werkzeug.utils import secure_filename
import logging
from config import Config
from document_processor import DocumentProcessor
from ai_extractor import AIExtractor

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config.from_object(Config)

# Initialize processors
document_processor = DocumentProcessor()
ai_extractor = AIExtractor()

@app.route('/')
def index():
    """Main upload page"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and processing"""
    try:
        if 'file' not in request.files:
            flash('No file selected')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected')
            return redirect(request.url)
        
        if file and document_processor.allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Extract text from document
            extracted_text = document_processor.extract_text(filepath)
            
            # Get extraction type from form
            extraction_type = request.form.get('extraction_type', 'general')
            
            # Try to use AI to extract information
            try:
                extracted_info = ai_extractor.extract_information(extracted_text, extraction_type)
            except Exception as ai_error:
                logger.warning(f"AI extraction failed: {ai_error}")
                # Fallback: return basic text analysis
                extracted_info = {
                    "error": "AI extraction failed - insufficient credits",
                    "extracted_text": extracted_text[:500] + "..." if len(extracted_text) > 500 else extracted_text,
                    "word_count": len(extracted_text.split()),
                    "character_count": len(extracted_text),
                    "message": "✅ Document uploaded successfully! Add credits to your DeepSeek account for AI analysis."
                }
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return render_template('results.html', 
                                 original_filename=filename,
                                 extracted_info=extracted_info,
                                 extraction_type=extraction_type)
        else:
            flash('Invalid file type. Please upload PDF, DOCX, or TXT files.')
            return redirect(request.url)
            
    except Exception as e:
        logger.error(f"Error processing file: {str(e)}")
        flash('An error occurred while processing your file. Please try again.')
        return redirect(url_for('index'))

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'document-ai-extractor'})

if __name__ == '__main__':
    # Create upload directory if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    app.run(debug=True, host='0.0.0.0', port=5001)
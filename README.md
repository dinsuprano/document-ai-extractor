# Document AI Extractor

A web-based application that allows users to upload documents (PDF, DOCX, TXT) and extract key information using OpenAI's powerful language models. The system provides an intuitive interface for document analysis with different extraction modes optimized for various document types.

## 🚀 Features

- **Multi-format Support**: Process PDF, DOCX, and TXT files
- **AI-Powered Extraction**: Uses OpenAI GPT models for intelligent information extraction
- **Multiple Extraction Types**: 
  - General Information
  - Business Documents
  - Personal Documents  
  - Legal Documents
- **User-Friendly Interface**: Clean, responsive web interface with drag-and-drop upload
- **Download Results**: Export extracted information as text files
- **Security**: File validation, size limits, and secure file handling

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- pip (Python package installer)
- An OpenAI API key

## 🛠️ Installation

### Step 1: Clone or Download the Project

```bash
# If you have git
git clone <repository-url>
cd document-ai-extractor

# Or download and extract the ZIP file, then navigate to the folder
cd document-ai-extractor
```

### Step 2: Create a Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

1. Copy the environment template:
```bash
cp .env.example .env
```

2. Edit the `.env` file and add your OpenAI API key:
```bash
# Edit .env file
nano .env  # or use your preferred text editor
```

3. Replace `your-openai-api-key-here` with your actual OpenAI API key:
```env
OPENAI_API_KEY=sk-your-actual-openai-api-key-here
```

### Step 5: Create Upload Directory

```bash
mkdir -p uploads
```

## 🔑 Getting an OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in to your account
3. Navigate to [API Keys](https://platform.openai.com/api-keys)
4. Click "Create new secret key"
5. Copy the key and add it to your `.env` file

**Note**: Keep your API key secure and never commit it to version control.

## 🚀 Running the Application

1. Make sure your virtual environment is activated:
```bash
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate     # On Windows
```

2. Start the Flask application:
```bash
python app.py
```

3. Open your web browser and navigate to:
```
http://localhost:5000
```

## 📱 How to Use

1. **Upload a Document**: 
   - Click "Browse Files" or drag and drop a document onto the upload area
   - Supported formats: PDF, DOCX, TXT
   - Maximum file size: 16MB

2. **Choose Extraction Type**:
   - **General Information**: For any type of document
   - **Business Document**: Optimized for business reports, proposals, etc.
   - **Personal Document**: For personal letters, resumes, etc.
   - **Legal Document**: For contracts, legal agreements, etc.

3. **Extract Information**: 
   - Click "Extract Information" to process the document
   - Wait for the AI to analyze and extract key information

4. **View Results**:
   - Review the extracted information in a structured format
   - Copy results to clipboard or download as a text file

## 📁 Project Structure

```
document-ai-extractor/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── document_processor.py # Document text extraction utilities
├── ai_extractor.py       # OpenAI integration and AI processing
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (create this)
├── .env.example         # Environment template
├── .gitignore           # Git ignore file
├── uploads/             # Directory for temporary file uploads
├── templates/           # HTML templates
│   ├── base.html        # Base template
│   ├── index.html       # Upload page
│   └── results.html     # Results display page
├── venv/               # Virtual environment (created during setup)
└── README.md           # This file
```

## ⚙️ Configuration Options

Edit the `.env` file to customize the application:

```env
# Flask Configuration
SECRET_KEY=your-secret-key-here
FLASK_ENV=development

# File Upload Configuration
UPLOAD_FOLDER=uploads
MAX_CONTENT_LENGTH=16777216  # 16MB in bytes
MAX_TEXT_LENGTH=10000        # Max characters sent to AI

# OpenAI Configuration
OPENAI_API_KEY=your-openai-api-key-here
OPENAI_MODEL=gpt-3.5-turbo   # or gpt-4

# AI Processing Configuration  
AI_TIMEOUT=30                # Timeout in seconds
```

## 🔒 Security Features

- **File Type Validation**: Only allows PDF, DOCX, and TXT files
- **File Size Limits**: Maximum 16MB file size
- **Secure Filename Handling**: Uses secure filename generation
- **Temporary File Cleanup**: Uploaded files are deleted after processing
- **Environment Variables**: Sensitive data stored in environment variables

## 🐛 Troubleshooting

### Common Issues:

1. **"Import could not be resolved" errors**:
   - Make sure virtual environment is activated
   - Install dependencies: `pip install -r requirements.txt`

2. **"No OpenAI API key" error**:
   - Check that your `.env` file exists and contains a valid API key
   - Ensure the API key starts with `sk-`

3. **File upload errors**:
   - Check file size (must be under 16MB)
   - Ensure file format is PDF, DOCX, or TXT
   - Verify uploads directory exists

4. **"Module not found" errors**:
   - Activate virtual environment: `source venv/bin/activate`
   - Reinstall dependencies: `pip install -r requirements.txt`

### Development Mode:

To run in development mode with debug enabled:
```bash
export FLASK_ENV=development
python app.py
```

## 📋 API Usage Costs

This application uses OpenAI's API, which charges based on usage:
- GPT-3.5-turbo: ~$0.002 per 1K tokens
- GPT-4: ~$0.03 per 1K tokens

Monitor your usage at [OpenAI Usage Dashboard](https://platform.openai.com/usage).

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Ensure all prerequisites are met
3. Verify your OpenAI API key is valid
4. Check that all dependencies are installed correctly

## 🔄 Updates

To update the application:
1. Pull latest changes (if using git)
2. Activate virtual environment
3. Update dependencies: `pip install -r requirements.txt --upgrade`
4. Restart the application

---

**Happy document processing! 🎉**
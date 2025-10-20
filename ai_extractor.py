"""
AI-powered information extraction using DeepSeek API (OpenAI-compatible)
"""
import openai
import logging
from typing import Dict, Optional
from config import Config
import json

logger = logging.getLogger(__name__)

class AIExtractor:
    """Handles AI-powered information extraction from text"""
    
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=Config.OPENAI_API_KEY,
            base_url=Config.OPENAI_BASE_URL
        )
        self.model = Config.OPENAI_MODEL
        self.max_text_length = Config.MAX_TEXT_LENGTH
    
    def extract_information(self, text: str, extraction_type: str = 'general') -> Dict:
        """Extract information from text using OpenAI API"""
        try:
            # Truncate text if too long
            if len(text) > self.max_text_length:
                text = text[:self.max_text_length] + "..."
                logger.warning(f"Text truncated to {self.max_text_length} characters")
            
            # Get the appropriate prompt based on extraction type
            prompt = self._get_prompt(extraction_type)
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": f"Please extract information from this document:\n\n{text}"}
                ],
                temperature=0.3,
                max_tokens=1500
            )
            
            # Parse the response
            extracted_content = response.choices[0].message.content
            
            # Try to parse as JSON if possible, otherwise return as text
            try:
                return json.loads(extracted_content)
            except json.JSONDecodeError:
                return {
                    "extraction_type": extraction_type,
                    "raw_response": extracted_content,
                    "formatted": self._format_response(extracted_content)
                }
                
        except Exception as e:
            logger.error(f"Error extracting information: {str(e)}")
            return {
                "error": f"Failed to extract information: {str(e)}",
                "extraction_type": extraction_type
            }
    
    def _get_prompt(self, extraction_type: str) -> str:
        """Get the appropriate prompt based on extraction type"""
        prompts = {
            'general': """
            You are an expert document analyzer. Extract key information from the provided document and return it in JSON format.
            Include the following if available:
            - Document type/category
            - Key entities (names, dates, locations, organizations)
            - Main topics or subjects
            - Important numbers or statistics
            - Summary of main points
            - Action items or next steps (if any)
            
            Return the response as valid JSON with clear field names.
            """,
            
            'business': """
            You are a business document analyzer. Extract business-relevant information and return it in JSON format.
            Focus on:
            - Company names and contacts
            - Financial information (amounts, budgets, costs)
            - Dates and deadlines
            - Project details
            - Key decisions or recommendations
            - Stakeholders involved
            
            Return the response as valid JSON with clear field names.
            """,
            
            'personal': """
            You are analyzing a personal document. Extract relevant personal information and return it in JSON format.
            Focus on:
            - Personal details (names, addresses, phone numbers)
            - Important dates
            - Key events or milestones
            - Tasks or reminders
            - Personal goals or objectives
            
            Return the response as valid JSON with clear field names.
            """,
            
            'legal': """
            You are a legal document analyzer. Extract legal information and return it in JSON format.
            Focus on:
            - Parties involved
            - Legal terms and conditions
            - Important dates and deadlines
            - Financial obligations
            - Rights and responsibilities
            - Key clauses or provisions
            
            Return the response as valid JSON with clear field names.
            """
        }
        
        return prompts.get(extraction_type, prompts['general'])
    
    def _format_response(self, response: str) -> str:
        """Format the AI response for better readability"""
        # Simple formatting for non-JSON responses
        lines = response.split('\n')
        formatted_lines = []
        
        for line in lines:
            line = line.strip()
            if line:
                # Add some basic formatting
                if line.endswith(':'):
                    formatted_lines.append(f"\n**{line}**")
                elif line.startswith('-') or line.startswith('•'):
                    formatted_lines.append(f"  {line}")
                else:
                    formatted_lines.append(line)
        
        return '\n'.join(formatted_lines)
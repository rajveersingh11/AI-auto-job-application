"""
Text Preprocessing and Resume Parsing
"""
import re
import json
import PyPDF2
from docx import Document
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')

class TextPreprocessor:
    """Preprocess text data"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
    
    def clean_text(self, text):
        """Clean and normalize text"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def tokenize(self, text):
        """Tokenize text"""
        return word_tokenize(text)
    
    def remove_stopwords(self, tokens):
        """Remove stopwords"""
        return [word for word in tokens if word not in self.stop_words]
    
    def lemmatize(self, tokens):
        """Lemmatize tokens"""
        return [self.lemmatizer.lemmatize(word) for word in tokens]
    
    def preprocess(self, text):
        """Complete preprocessing pipeline"""
        text = self.clean_text(text)
        tokens = self.tokenize(text)
        tokens = self.remove_stopwords(tokens)
        tokens = self.lemmatize(tokens)
        return ' '.join(tokens)


class ResumeParser:
    """Parse resumes and extract information"""
    
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        
        # Common skill patterns
        self.skill_patterns = [
            r'\b(python|java|javascript|c\+\+|sql|html|css|react|angular|vue|node)\b',
            r'\b(machine learning|deep learning|nlp|data science|ai|ml)\b',
            r'\b(aws|azure|gcp|docker|kubernetes|jenkins)\b',
        ]
    
    def extract_text_from_pdf(self, filepath):
        """Extract text from PDF"""
        text = ""
        try:
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
        except Exception as e:
            print(f"Error reading PDF: {e}")
        return text
    
    def extract_text_from_docx(self, filepath):
        """Extract text from DOCX"""
        text = ""
        try:
            doc = Document(filepath)
            for para in doc.paragraphs:
                text += para.text + "\n"
        except Exception as e:
            print(f"Error reading DOCX: {e}")
        return text
    
    def extract_skills(self, text):
        """Extract skills from text"""
        skills = set()
        text_lower = text.lower()
        
        for pattern in self.skill_patterns:
            matches = re.finditer(pattern, text_lower)
            for match in matches:
                skills.add(match.group())
        
        return list(skills)
    
    def extract_experience_years(self, text):
        """Extract years of experience"""
        # Look for patterns like "5 years of experience"
        pattern = r'(\d+)\s*(?:\+)?\s*years?\s+(?:of\s+)?experience'
        matches = re.findall(pattern, text.lower())
        
        if matches:
            return max([int(m) for m in matches])
        return 0
    
    def parse(self, filepath):
        """Parse resume file"""
        # Extract text based on file type
        if filepath.endswith('.pdf'):
            text = self.extract_text_from_pdf(filepath)
        elif filepath.endswith('.docx'):
            text = self.extract_text_from_docx(filepath)
        else:
            raise ValueError("Unsupported file format")
        
        # Extract information
        skills = self.extract_skills(text)
        experience_years = self.extract_experience_years(text)
        
        return {
            'text': text,
            'skills': json.dumps(skills),
            'experience_years': experience_years,
            'education': json.dumps({})  # Placeholder
        }

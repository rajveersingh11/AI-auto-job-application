"""
Resume Service
"""
import os
from datetime import datetime
from werkzeug.utils import secure_filename
from app import db
from app.models import Resume
from ml_engine.preprocessing.text_preprocessor import ResumeParser

class ResumeService:
    """Handle resume operations"""
    
    def __init__(self):
        self.parser = ResumeParser()
        self.upload_folder = 'data/resumes'
    
    def process_resume(self, user_id, file):
        """Save and parse resume file"""
        filename = secure_filename(file.filename)
        filepath = os.path.join(self.upload_folder, f"{user_id}_{filename}")
        file.save(filepath)
        
        # Parse resume
        parsed_data = self.parser.parse(filepath)
        
        # Check if resume exists
        resume = Resume.query.filter_by(user_id=user_id).first()
        
        if resume:
            # Update existing
            resume.file_path = filepath
            resume.original_filename = filename
            resume.skills = parsed_data.get('skills')
            resume.experience_years = parsed_data.get('experience_years')
            resume.education = parsed_data.get('education')
            resume.resume_text = parsed_data.get('text')
            resume.parsed_at = datetime.utcnow()
        else:
            # Create new
            resume = Resume(
                user_id=user_id,
                file_path=filepath,
                original_filename=filename,
                skills=parsed_data.get('skills'),
                experience_years=parsed_data.get('experience_years'),
                education=parsed_data.get('education'),
                resume_text=parsed_data.get('text'),
                parsed_at=datetime.utcnow()
            )
            db.session.add(resume)
        
        db.session.commit()
        return resume

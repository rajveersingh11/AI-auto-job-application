from datetime import datetime
from app import db

class Resume(db.Model):
    __tablename__ = 'resumes'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    file_path = db.Column(db.String(255), nullable=False)
    skills = db.Column(db.Text)
    experience_years = db.Column(db.Integer)
    resume_text = db.Column(db.Text)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        import json
        return {
            'id': self.id,
            'skills': json.loads(self.skills) if self.skills else [],
            'experience_years': self.experience_years
        }

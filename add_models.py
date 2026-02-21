# Add all model files

models_dir = "backend/app/models"

# User model
user_model = '''from datetime import datetime
from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(20))
    location = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    resume = db.relationship('Resume', backref='user', uselist=False, cascade='all, delete-orphan')
    applications = db.relationship('Application', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'location': self.location
        }
'''

# Resume model  
resume_model = '''from datetime import datetime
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
'''

# Job model
job_model = '''from datetime import datetime
from app import db

class Job(db.Model):
    __tablename__ = 'jobs'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    company = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(200))
    description = db.Column(db.Text, nullable=False)
    requirements = db.Column(db.Text)
    category = db.Column(db.String(100))
    is_active = db.Column(db.Boolean, default=True)
    
    applications = db.relationship('Application', backref='job', lazy='dynamic')
    
    def to_dict(self, include_description=True):
        data = {
            'id': self.id,
            'title': self.title,
            'company': self.company,
            'location': self.location,
            'category': self.category
        }
        if include_description:
            data['description'] = self.description
            data['requirements'] = self.requirements
        return data
'''

# Application model
application_model = '''from datetime import datetime
from app import db

class Application(db.Model):
    __tablename__ = 'applications'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'), nullable=False)
    status = db.Column(db.String(50), default='submitted')
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text)
    
    def to_dict(self):
        return {
            'id': self.id,
            'status': self.status,
            'applied_date': self.applied_date.isoformat() if self.applied_date else None,
            'job': self.job.to_dict(include_description=False) if self.job else None
        }
'''

# MatchScore model
match_score_model = '''from datetime import datetime
from app import db

class MatchScore(db.Model):
    __tablename__ = 'match_scores'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'), nullable=False)
    score = db.Column(db.Float, nullable=False)
    calculated_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    job = db.relationship('Job', backref='match_scores')
    
    def to_dict(self):
        return {
            'id': self.id,
            'score': self.score,
            'job': self.job.to_dict(include_description=False) if self.job else None
        }

class CoverLetter(db.Model):
    __tablename__ = 'cover_letters'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    generated_date = db.Column(db.DateTime, default=datetime.utcnow)
'''

# __init__ model
init_model = '''from app.models.user import User
from app.models.resume import Resume
from app.models.job import Job
from app.models.application import Application
from app.models.match_score import MatchScore, CoverLetter
'''

# Write all files
with open(f"{models_dir}/user.py", "w") as f:
    f.write(user_model)

with open(f"{models_dir}/resume.py", "w") as f:
    f.write(resume_model)

with open(f"{models_dir}/job.py", "w") as f:
    f.write(job_model)

with open(f"{models_dir}/application.py", "w") as f:
    f.write(application_model)

with open(f"{models_dir}/match_score.py", "w") as f:
    f.write(match_score_model)

with open(f"{models_dir}/__init__.py", "w") as f:
    f.write(init_model)

print("All model files created!")

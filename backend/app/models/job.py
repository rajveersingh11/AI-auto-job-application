from datetime import datetime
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

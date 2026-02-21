from datetime import datetime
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

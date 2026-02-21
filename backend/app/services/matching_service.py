"""
Matching Service
"""
from datetime import datetime
import json
from app import db
from app.models import Resume, Job, MatchScore
from ml_engine.matching.matcher import JobMatcher

class MatchingService:
    """Handle job matching operations"""
    
    def __init__(self):
        self.matcher = JobMatcher()
    
    def calculate_match(self, user_id, job_id):
        """Calculate match score between resume and job"""
        resume = Resume.query.filter_by(user_id=user_id).first()
        job = Job.query.get(job_id)
        
        if not resume or not job:
            raise ValueError("Resume or job not found")
        
        # Calculate score
        result = self.matcher.calculate_similarity(
            resume.resume_text,
            job.description + " " + (job.requirements or "")
        )
        
        # Check if match exists
        match = MatchScore.query.filter_by(
            user_id=user_id,
            job_id=job_id
        ).first()
        
        if match:
            match.score = result['score']
            match.match_details = json.dumps(result['details'])
            match.calculated_date = datetime.utcnow()
        else:
            match = MatchScore(
                user_id=user_id,
                job_id=job_id,
                score=result['score'],
                match_details=json.dumps(result['details'])
            )
            db.session.add(match)
        
        db.session.commit()
        return match
    
    def get_match_history(self, user_id):
        """Get user's match history"""
        matches = MatchScore.query.filter_by(user_id=user_id)\
            .order_by(MatchScore.calculated_date.desc())\
            .all()
        
        return [match.to_dict() for match in matches]

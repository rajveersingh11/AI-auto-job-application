"""
Job Recommendation Engine
"""
from app.models import Job, MatchScore

class JobRecommender:
    """Recommend jobs to users"""
    
    def recommend(self, user_id, limit=10, min_score=60):
        """Get job recommendations for user"""
        # Get top matching jobs
        recommendations = MatchScore.query\
            .filter_by(user_id=user_id)\
            .filter(MatchScore.score >= min_score)\
            .order_by(MatchScore.score.desc())\
            .limit(limit)\
            .all()
        
        return [rec.to_dict() for rec in recommendations]

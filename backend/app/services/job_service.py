"""
Job Service
"""
from app.models import Job

class JobService:
    """Handle job operations"""
    
    def get_jobs(self, page=1, per_page=20, category=None):
        """Get paginated jobs"""
        query = Job.query.filter_by(is_active=True)
        
        if category:
            query = query.filter_by(category=category)
        
        return query.paginate(page=page, per_page=per_page)
    
    def get_recommendations(self, user_id):
        """Get job recommendations for user"""
        from app.models import MatchScore
        
        # Get top matches
        matches = MatchScore.query.filter_by(user_id=user_id)\
            .filter(MatchScore.score >= 60)\
            .order_by(MatchScore.score.desc())\
            .limit(10)\
            .all()
        
        return [match.to_dict() for match in matches]

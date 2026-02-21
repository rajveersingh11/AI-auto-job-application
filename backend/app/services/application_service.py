"""
Application Service
"""
from datetime import datetime
from app import db
from app.models import Application

class ApplicationService:
    """Handle application operations"""
    
    def create_application(self, user_id, job_id, notes=None):
        """Create new application"""
        application = Application(
            user_id=user_id,
            job_id=job_id,
            notes=notes,
            status='submitted'
        )
        
        db.session.add(application)
        db.session.commit()
        
        return application

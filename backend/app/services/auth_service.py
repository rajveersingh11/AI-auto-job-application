"""
Authentication Service
"""
from app import db
from app.models import User

class AuthService:
    """Handle authentication operations"""
    
    def create_user(self, name, email, password, phone=None, location=None):
        """Create new user"""
        user = User(
            name=name,
            email=email,
            phone=phone,
            location=location
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        return user

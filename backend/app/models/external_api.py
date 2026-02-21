from datetime import datetime
from app import db


class ExternalAPI(db.Model):
    """External Job API Configuration Model"""
    
    __tablename__ = "external_apis"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    
    # API Info
    api_name = db.Column(db.String(100), nullable=False)
    api_key = db.Column(db.String(255), nullable=False)
    base_url = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), default="active")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "api_name": self.api_name,
            "base_url": self.base_url,
            "status": self.status,
            "created_at": self.created_at.isoformat()
        }

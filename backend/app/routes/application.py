"""
Application Routes
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Application
from app.services.application_service import ApplicationService

bp = Blueprint('application', __name__, url_prefix='/api/applications')
application_service = ApplicationService()

@bp.route('/', methods=['POST'])
@jwt_required()
def create_application():
    """Submit job application"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        application = application_service.create_application(
            user_id=user_id,
            job_id=data['job_id'],
            notes=data.get('notes')
        )
        
        return jsonify({
            'message': 'Application submitted successfully',
            'application': application.to_dict()
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/', methods=['GET'])
@jwt_required()
def get_applications():
    """Get user's applications"""
    try:
        user_id = get_jwt_identity()
        applications = Application.query.filter_by(user_id=user_id).all()
        
        return jsonify({
            'applications': [app.to_dict() for app in applications]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<int:app_id>', methods=['PUT'])
@jwt_required()
def update_application(app_id):
    """Update application status"""
    try:
        user_id = get_jwt_identity()
        app = Application.query.filter_by(id=app_id, user_id=user_id).first()
        
        if not app:
            return jsonify({'error': 'Application not found'}), 404
        
        data = request.get_json()
        if 'status' in data:
            app.status = data['status']
        if 'notes' in data:
            app.notes = data['notes']
            
        db.session.commit()
        return jsonify(app.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

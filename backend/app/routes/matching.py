"""
Matching Routes
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.matching_service import MatchingService

bp = Blueprint('matching', __name__, url_prefix='/api/match')
matching_service = MatchingService()

@bp.route('/calculate', methods=['POST'])
@jwt_required()
def calculate_match():
    """Calculate match score between resume and job"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        match_score = matching_service.calculate_match(
            user_id=user_id,
            job_id=data['job_id']
        )
        
        return jsonify(match_score.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/history', methods=['GET'])
@jwt_required()
def get_match_history():
    """Get user's match history"""
    try:
        user_id = get_jwt_identity()
        history = matching_service.get_match_history(user_id)
        return jsonify({'history': history}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

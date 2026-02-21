from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Resume
from app.services.resume_service import ResumeService

bp = Blueprint('resume', __name__, url_prefix='/api/resume')
resume_service = ResumeService()

@bp.route('/upload', methods=['POST'])
@jwt_required()
def upload_resume():
    try:
        user_id = get_jwt_identity()
        
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        resume = resume_service.process_resume(user_id, file)
        
        return jsonify({
            'message': 'Resume uploaded successfully',
            'resume': resume.to_dict()
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/', methods=['GET'])
@jwt_required()
def get_resume():
    user_id = get_jwt_identity()
    resume = Resume.query.filter_by(user_id=user_id).first()
    
    if not resume:
        return jsonify({'error': 'Resume not found'}), 404
    
    return jsonify(resume.to_dict()), 200

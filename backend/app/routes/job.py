"""
Job Routes
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Job
from app.services.job_service import JobService

bp = Blueprint('job', __name__, url_prefix='/api/jobs')
job_service = JobService()

@bp.route('/', methods=['GET'])
def get_jobs():
    """Get all active jobs with pagination"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        category = request.args.get('category')
        
        jobs = job_service.get_jobs(page, per_page, category)
        
        return jsonify({
            'jobs': [job.to_dict(include_description=False) for job in jobs.items],
            'total': jobs.total,
            'pages': jobs.pages,
            'current_page': jobs.page
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/<int:job_id>', methods=['GET'])
def get_job(job_id):
    """Get job details"""
    try:
        job = Job.query.get(job_id)
        if not job:
            return jsonify({'error': 'Job not found'}), 404
        return jsonify(job.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/recommend', methods=['GET'])
@jwt_required()
def get_recommendations():
    """Get job recommendations for user"""
    try:
        user_id = get_jwt_identity()
        recommendations = job_service.get_recommendations(user_id)
        return jsonify({'recommendations': recommendations}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

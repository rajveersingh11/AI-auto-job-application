"""
Seed database with sample jobs
"""
from app import create_app, db
from app.models import Job
from config import get_config

def seed_jobs():
    app = create_app(get_config())
    with app.app_context():
        # Sample jobs
        jobs = [
            Job(
                title="Python Developer",
                company="Tech Corp",
                location="Remote",
                description="Looking for Python developer with ML experience",
                requirements="Python, Flask, Machine Learning",
                category="IT"
            ),
            # Add more jobs
        ]
        
        for job in jobs:
            db.session.add(job)
        
        db.session.commit()
        print("Jobs seeded successfully!")

if __name__ == '__main__':
    seed_jobs()

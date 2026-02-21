"""
Data Integration Script for AI Job Auto-Apply System
Loads datasets and populates the database
"""

import pandas as pd
import json
import sys
import os
from datetime import datetime
import re

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.app import create_app, db
from backend.app.models import User, Resume, Job, MatchScore
from backend.config import get_config


class DataIntegrator:
    """Integrate datasets into the application database"""
    
    def __init__(self, data_path='/tmp'):
        self.data_path = data_path
        self.app = create_app(get_config())
        
    def load_resumes(self, limit=None):
        """Load resumes from UpdatedResumeDataSet.csv"""
        print("\n" + "="*60)
        print("LOADING RESUMES")
        print("="*60)
        
        filepath = os.path.join(self.data_path, 'UpdatedResumeDataSet.csv')
        df = pd.read_csv(filepath)
        
        if limit:
            df = df.head(limit)
        
        print(f"Found {len(df)} resumes")
        
        with self.app.app_context():
            loaded_count = 0
            
            for idx, row in df.iterrows():
                try:
                    # Create a demo user for this resume
                    email = f"user_{idx}@demo.com"
                    
                    # Check if user exists
                    user = User.query.filter_by(email=email).first()
                    if not user:
                        user = User(
                            name=f"Demo User {idx}",
                            email=email
                        )
                        user.set_password("demo123")
                        db.session.add(user)
                        db.session.flush()  # Get user ID
                    
                    # Extract skills and info
                    resume_text = row['Resume']
                    category = row['Category']
                    skills = self.extract_skills_from_text(resume_text)
                    experience = self.extract_experience_years(resume_text)
                    
                    # Create resume
                    resume = Resume(
                        user_id=user.id,
                        file_path=f"data/resumes/demo_{idx}.txt",
                        skills=json.dumps(skills),
                        experience_years=experience,
                        resume_text=resume_text[:5000],  # Limit text length
                        category=category,
                        parsed_at=datetime.utcnow()
                    )
                    
                    db.session.add(resume)
                    loaded_count += 1
                    
                    if loaded_count % 50 == 0:
                        db.session.commit()
                        print(f"Loaded {loaded_count} resumes...")
                        
                except Exception as e:
                    print(f"Error loading resume {idx}: {e}")
                    continue
            
            db.session.commit()
            print(f"\n✓ Successfully loaded {loaded_count} resumes")
    
    def load_jobs(self, limit=None):
        """Load jobs from job_postings.csv"""
        print("\n" + "="*60)
        print("LOADING JOB POSTINGS")
        print("="*60)
        
        filepath = os.path.join(self.data_path, 'job_postings.csv')
        df = pd.read_csv(filepath)
        
        if limit:
            df = df.head(limit)
        
        print(f"Found {len(df)} job postings")
        
        with self.app.app_context():
            loaded_count = 0
            
            for idx, row in df.iterrows():
                try:
                    # Skip if missing critical data
                    if pd.isna(row['title']) or pd.isna(row['description']):
                        continue
                    
                    # Determine category from title
                    category = self.determine_job_category(row['title'])
                    
                    job = Job(
                        title=row['title'][:200],
                        company=row.get('company_id', 'Unknown')[:200],
                        location=row.get('location', 'Remote')[:200] if not pd.isna(row.get('location')) else 'Remote',
                        description=row['description'][:5000] if not pd.isna(row['description']) else '',
                        requirements=row.get('skills_desc', '')[:2000] if not pd.isna(row.get('skills_desc')) else '',
                        salary_range=self.format_salary(row),
                        experience_required=row.get('formatted_experience_level', 'Not specified'),
                        category=category,
                        job_type=row.get('formatted_work_type', 'Full-time'),
                        remote=bool(row.get('remote_allowed', False)),
                        external_url=row.get('job_posting_url', ''),
                        source='LinkedIn',
                        posted_date=self.parse_date(row.get('listed_time')),
                        is_active=True
                    )
                    
                    db.session.add(job)
                    loaded_count += 1
                    
                    if loaded_count % 100 == 0:
                        db.session.commit()
                        print(f"Loaded {loaded_count} jobs...")
                    
                except Exception as e:
                    print(f"Error loading job {idx}: {e}")
                    continue
            
            db.session.commit()
            print(f"\n✓ Successfully loaded {loaded_count} jobs")
    
    def load_job_skills(self):
        """Load job skills mapping"""
        print("\n" + "="*60)
        print("LOADING JOB SKILLS")
        print("="*60)
        
        filepath = '/mnt/user-data/uploads/job_skills.csv'
        if not os.path.exists(filepath):
            print("Job skills file not found")
            return
        
        df = pd.read_csv(filepath)
        print(f"Found {len(df)} job-skill mappings")
        
        # Store in a dictionary for later use
        job_skills_map = df.groupby('job_id')['skill_abr'].apply(list).to_dict()
        print(f"✓ Loaded skills for {len(job_skills_map)} jobs")
        
        return job_skills_map
    
    def extract_skills_from_text(self, text):
        """Extract skills from resume text"""
        # Common programming languages and technologies
        skill_patterns = [
            r'\b(python|java|javascript|c\+\+|c#|ruby|php|swift|kotlin|go|rust)\b',
            r'\b(react|angular|vue|node\.?js|express|django|flask|spring)\b',
            r'\b(sql|mysql|postgresql|mongodb|redis|elasticsearch)\b',
            r'\b(aws|azure|gcp|docker|kubernetes|jenkins|git)\b',
            r'\b(machine learning|deep learning|nlp|data science|ai|ml)\b',
            r'\b(html|css|bootstrap|tailwind|sass)\b',
            r'\b(excel|powerpoint|tableau|power bi)\b',
        ]
        
        skills = set()
        text_lower = text.lower()
        
        for pattern in skill_patterns:
            matches = re.finditer(pattern, text_lower, re.IGNORECASE)
            for match in matches:
                skills.add(match.group().lower())
        
        return list(skills)[:20]  # Limit to 20 skills
    
    def extract_experience_years(self, text):
        """Extract years of experience"""
        patterns = [
            r'(\d+)\s*(?:\+)?\s*years?\s+(?:of\s+)?experience',
            r'experience[:\s]+(\d+)\s*years?',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text.lower())
            if match:
                return int(match.group(1))
        
        return 0
    
    def determine_job_category(self, title):
        """Determine job category from title"""
        title_lower = title.lower()
        
        categories = {
            'Data Science': ['data scientist', 'data analyst', 'machine learning', 'ml engineer'],
            'Software Engineering': ['software engineer', 'developer', 'programmer', 'sde'],
            'Web Development': ['web developer', 'frontend', 'backend', 'full stack'],
            'DevOps': ['devops', 'sre', 'cloud engineer', 'infrastructure'],
            'Product Management': ['product manager', 'pm', 'product owner'],
            'Sales': ['sales', 'account executive', 'business development'],
            'Marketing': ['marketing', 'digital marketing', 'seo', 'content'],
            'HR': ['human resources', 'recruiter', 'hr', 'talent'],
            'Finance': ['financial', 'accountant', 'finance', 'cfo'],
            'Design': ['designer', 'ux', 'ui', 'graphic'],
        }
        
        for category, keywords in categories.items():
            if any(keyword in title_lower for keyword in keywords):
                return category
        
        return 'General'
    
    def format_salary(self, row):
        """Format salary information"""
        try:
            min_sal = row.get('min_salary')
            max_sal = row.get('max_salary')
            med_sal = row.get('med_salary')
            pay_period = row.get('pay_period', 'YEARLY')
            
            if pd.notna(min_sal) and pd.notna(max_sal):
                return f"${int(min_sal):,} - ${int(max_sal):,} {pay_period}"
            elif pd.notna(med_sal):
                return f"${int(med_sal):,} {pay_period}"
            else:
                return "Not specified"
        except:
            return "Not specified"
    
    def parse_date(self, date_value):
        """Parse date from various formats"""
        if pd.isna(date_value):
            return None
        
        try:
            # Try timestamp
            return datetime.fromtimestamp(int(date_value) / 1000)
        except:
            try:
                return pd.to_datetime(date_value)
            except:
                return None
    
    def calculate_initial_matches(self, limit=100):
        """Calculate initial match scores for testing"""
        print("\n" + "="*60)
        print("CALCULATING INITIAL MATCH SCORES")
        print("="*60)
        
        from backend.app.services.matching_service import MatchingService
        
        with self.app.app_context():
            users = User.query.limit(limit).all()
            jobs = Job.query.limit(100).all()
            
            matching_service = MatchingService()
            calculated = 0
            
            for user in users:
                if not user.resume:
                    continue
                
                # Calculate match for top 10 jobs
                for job in jobs[:10]:
                    try:
                        matching_service.calculate_match(user.id, job.id)
                        calculated += 1
                        
                        if calculated % 50 == 0:
                            print(f"Calculated {calculated} matches...")
                    except Exception as e:
                        continue
            
            print(f"\n✓ Calculated {calculated} match scores")
    
    def print_statistics(self):
        """Print database statistics"""
        print("\n" + "="*60)
        print("DATABASE STATISTICS")
        print("="*60)
        
        with self.app.app_context():
            user_count = User.query.count()
            resume_count = Resume.query.count()
            job_count = Job.query.count()
            match_count = MatchScore.query.count()
            
            print(f"\nUsers: {user_count}")
            print(f"Resumes: {resume_count}")
            print(f"Jobs: {job_count}")
            print(f"Match Scores: {match_count}")
            
            # Category distribution
            print("\nJob Categories:")
            jobs = Job.query.all()
            categories = {}
            for job in jobs:
                categories[job.category] = categories.get(job.category, 0) + 1
            
            for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True)[:10]:
                print(f"  {cat}: {count}")


def main():
    """Main integration function"""
    integrator = DataIntegrator()
    
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║   AI Job Auto-Apply System - Data Integration         ║
    ║                                                        ║
    ║   This script will load your datasets into database   ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    # Load data in stages
    print("\nStage 1: Loading Resumes...")
    integrator.load_resumes(limit=200)  # Load first 200 resumes
    
    print("\nStage 2: Loading Jobs...")
    integrator.load_jobs(limit=500)  # Load first 500 jobs
    
    print("\nStage 3: Loading Job Skills...")
    integrator.load_job_skills()
    
    print("\nStage 4: Calculating Matches...")
    integrator.calculate_initial_matches(limit=50)  # Calculate for first 50 users
    
    print("\nStage 5: Statistics...")
    integrator.print_statistics()
    
    print("\n" + "="*60)
    print("✓ DATA INTEGRATION COMPLETE!")
    print("="*60)
    print("\nYour database is now populated with:")
    print("  • Real resume data from 25+ categories")
    print("  • LinkedIn job postings with full details")
    print("  • Pre-calculated match scores")
    print("\nYou can now:")
    print("  1. Start the backend: python backend/run.py")
    print("  2. Test the API endpoints")
    print("  3. View recommendations")
    print("="*60)


if __name__ == '__main__':
    main()

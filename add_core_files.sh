#!/bin/bash

# Add README.md
cat > README.md << 'EOF'
# AI-Based Job Auto-Apply System

An intelligent job application system using Machine Learning and NLP.

## Quick Start

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run.py

# Frontend  
cd frontend
npm install
npm start
```

## Features
- Resume Parsing
- Job Matching
- AI Recommendations
- Application Tracking

See full documentation in docs/
EOF

# Add .gitignore
cat > .gitignore << 'EOF'
__pycache__/
*.pyc
venv/
.env
*.db
*.sqlite
node_modules/
data/resumes/*.pdf
data/resumes/*.docx
*.log
.DS_Store
EOF

# Add requirements.txt
cat > backend/requirements.txt << 'EOF'
Flask==3.0.0
Flask-CORS==4.0.0
Flask-SQLAlchemy==3.1.1
Flask-Migrate==4.0.5
Flask-JWT-Extended==4.6.0
python-dotenv==1.0.0
SQLAlchemy==2.0.25
psycopg2-binary==2.9.9
PyPDF2==3.0.1
pdfplumber==0.10.3
python-docx==1.1.0
scikit-learn==1.4.0
numpy==1.26.3
pandas==2.1.4
nltk==3.8.1
spacy==3.7.2
regex==2023.12.25
requests==2.31.0
bcrypt==4.1.2
pytest==7.4.4
EOF

#Add config.py
cat > backend/config.py << 'EOF'
import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///job_auto_apply.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-secret')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)
    UPLOAD_FOLDER = '../data/resumes'
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
    CORS_ORIGINS = ['http://localhost:3000']

def get_config():
    return Config
EOF

# Add run.py
cat > backend/run.py << 'EOF'
from app import create_app
from config import get_config

app = create_app(get_config())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
EOF

# Add app/__init__.py
cat > backend/app/__init__.py << 'EOF'
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(config_class):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    CORS(app, origins=app.config['CORS_ORIGINS'])
    
    from app.routes import auth, resume, job, application, matching
    app.register_blueprint(auth.bp)
    app.register_blueprint(resume.bp)
    app.register_blueprint(job.bp)
    app.register_blueprint(application.bp)
    app.register_blueprint(matching.bp)
    
    with app.app_context():
        db.create_all()
    
    return app
EOF

echo "Core files added!"

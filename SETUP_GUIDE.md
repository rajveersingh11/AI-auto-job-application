# Complete Setup Guide

## Quick Start (3 Steps)

### 1. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python run.py
```

### 2. Frontend Setup  
```bash
cd frontend
npm install
cp .env.example .env
npm start
```

### 3. Initialize Data
```bash
# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"

# Seed sample jobs (optional)
python scripts/seed_jobs.py
```

## Project Structure
```
ai-job-auto-apply/
├── backend/           # Flask API
│   ├── app/
│   │   ├── models/    # Database models
│   │   ├── routes/    # API endpoints  
│   │   ├── services/  # Business logic
│   │   └── utils/     # Utilities
│   ├── config.py      # Configuration
│   └── run.py         # Entry point
├── ml_engine/         # ML algorithms
├── frontend/          # React UI
├── data/             # Uploaded files
└── tests/            # Test files
```

## API Endpoints

### Authentication
- POST `/api/auth/register` - Register user
- POST `/api/auth/login` - Login
- GET `/api/auth/profile` - Get profile

### Resume
- POST `/api/resume/upload` - Upload resume
- GET `/api/resume/` - Get user resume

### Jobs
- GET `/api/jobs/` - List jobs
- GET `/api/jobs/:id` - Job details
- GET `/api/jobs/recommend` - Get recommendations

### Applications
- POST `/api/applications/` - Apply to job
- GET `/api/applications/` - Get applications
- PUT `/api/applications/:id` - Update status

### Matching
- POST `/api/match/calculate` - Calculate match
- GET `/api/match/history` - Match history

## Development Workflow

1. Create feature branch
2. Make changes
3. Test locally
4. Commit & push
5. Create pull request

## Testing
```bash
cd backend
pytest tests/
```

## Deployment

### Local
```bash
docker-compose up
```

### Heroku
```bash
heroku create
git push heroku main
```

## Troubleshooting

### Database Issues
```bash
rm job_auto_apply.db
python run.py  # Will recreate
```

### Import Errors
```bash
pip install -r requirements.txt --force-reinstall
```

## Next Steps

1. Add sample resumes to `data/resumes/`
2. Run job scraper to populate jobs
3. Test resume upload
4. Test job matching
5. Deploy to production

## Support

- Issues: GitHub Issues
- Docs: `/docs` folder
- API Docs: `/docs/API.md`

Happy coding! 🚀

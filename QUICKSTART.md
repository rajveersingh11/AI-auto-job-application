# 🚀 QUICK START GUIDE

Get your AI Job Auto-Apply System running in 5 minutes!

## Prerequisites
- Python 3.8+
- Node.js 14+ (for frontend)
- Git

## Step 1: Setup Backend (2 minutes)

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env

# Initialize database with REAL DATA
cd ..
python scripts/data_integration.py
```

**What this does:**
- ✓ Loads 200 real resumes (25 categories)
- ✓ Loads 500 LinkedIn job postings
- ✓ Calculates initial match scores
- ✓ Creates demo users for testing

## Step 2: Start Backend (30 seconds)

```bash
cd backend
python run.py
```

Backend will start on `http://localhost:5000`

## Step 3: Test with Sample Data (1 minute)

### Login as Demo User
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user_0@demo.com","password":"demo123"}'
```

### Get Job Recommendations
```bash
curl http://localhost:5000/api/jobs/recommend \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Browse Jobs
```bash
curl http://localhost:5000/api/jobs/
```

## Step 4: Frontend (Optional - 2 minutes)

```bash
cd frontend
npm install
npm start
```

Frontend will start on `http://localhost:3000`

## Demo Users

The integration script creates demo users:
- **Email:** user_0@demo.com to user_199@demo.com
- **Password:** demo123 (for all)

Each user has a real resume with extracted skills!

## Quick Tests

### Test Resume API
```bash
# Get resume for logged-in user
GET /api/resume/
```

### Test Job Matching
```bash
# Calculate match score
POST /api/match/calculate
{
  "job_id": 1
}
```

### Test Applications
```bash
# Submit application
POST /api/applications/
{
  "job_id": 1,
  "notes": "I'm interested in this position"
}
```

## What's Included

✓ **Real Data**
- 200 resumes from 25 categories
- 500 LinkedIn job postings
- Pre-calculated match scores

✓ **Working Features**
- User authentication
- Resume parsing
- Job matching (TF-IDF + Cosine Similarity)
- Job recommendations
- Application tracking

✓ **API Endpoints**
- 15+ RESTful endpoints
- JWT authentication
- Full CRUD operations

## Troubleshooting

**Port already in use:**
```bash
# Change port in backend/run.py
app.run(port=5001)
```

**Database errors:**
```bash
# Delete and recreate
rm backend/job_auto_apply.db
python scripts/data_integration.py
```

**Missing dependencies:**
```bash
pip install -r backend/requirements.txt --force-reinstall
```

## Next Steps

1. ✓ System is running with real data
2. Test all API endpoints
3. Build frontend UI
4. Add more features
5. Deploy to production!

## Support

- Check `docs/API.md` for API documentation
- See `SETUP_GUIDE.md` for detailed setup
- Review `Dataset_Integration_Guide.docx` for data details

---

**Your AI Job Auto-Apply System is now live with real LinkedIn data! 🎉**

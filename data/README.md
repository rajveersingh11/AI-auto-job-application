# Data Directory

## Structure
- `raw/` - Original datasets (CSV and ZIP files)
- `resumes/` - Uploaded user resumes
- `jobs/` - Scraped job data
- `processed/` - Processed and cleaned data

## Datasets Included

### Resume Dataset
- **UpdatedResumeDataSet.csv** - 962 resumes across 25 categories

### Job Datasets  
- **job_postings.csv** - 100,000+ LinkedIn job postings
- **companies.csv** - 50,000+ company profiles
- **job_skills.csv** - Job-skill mappings
- **benefits.csv** - Job benefits data
- **job_industries.csv** - Job industry classifications
- **company_industries.csv** - Company industry mappings
- **company_specialities.csv** - Company specializations
- **employee_counts.csv** - Employee and follower counts

## Usage

Run the integration script:
```bash
python scripts/data_integration.py
```

This will populate your database with real data!

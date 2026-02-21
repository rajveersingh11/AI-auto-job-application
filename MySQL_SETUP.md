# 🗄️ MYSQL SETUP GUIDE

Quick guide to switch from SQLite to MySQL.

## Why MySQL?
- ✅ Production-ready
- ✅ Better performance
- ✅ Multiple concurrent users
- ✅ No file locking issues

## Quick Setup (5 Minutes)

### 1. Install MySQL

**Ubuntu/Linux:**
```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql
sudo mysql_secure_installation
```

**macOS:**
```bash
brew install mysql
brew services start mysql
mysql_secure_installation
```

**Windows:**
- Download from https://dev.mysql.com/downloads/installer/
- Run installer and follow wizard

### 2. Run Setup Script
```bash
# Automated setup
python scripts/mysql_setup.py

# Enter when prompted:
# - Host: localhost
# - Port: 3306
# - Database: job_auto_apply
# - User: job_app_user
# - Password: [your secure password]
```

This creates:
- `mysql_setup.sql` - Database creation script
- `backend/.env` - Configuration file

### 3. Create Database
```bash
# Run the generated SQL script
mysql -u root -p < mysql_setup.sql
```

### 4. Install Python Libraries
```bash
cd backend
pip install pymysql cryptography
```

### 5. Initialize Database
```bash
# Create tables
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 6. Load Data
```bash
cd ..
python scripts/data_integration.py
```

### 7. Start Application
```bash
cd backend
python run.py
```

## Connection String

Your `.env` file will contain:
```
DATABASE_URL=mysql+pymysql://job_app_user:password@localhost:3306/job_auto_apply
```

## Manual Setup

If you prefer manual setup:

```sql
-- Login to MySQL
mysql -u root -p

-- Create database
CREATE DATABASE job_auto_apply CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create user
CREATE USER 'job_app_user'@'localhost' IDENTIFIED BY 'your_password';

-- Grant privileges
GRANT ALL PRIVILEGES ON job_auto_apply.* TO 'job_app_user'@'localhost';
FLUSH PRIVILEGES;

-- Verify
SHOW DATABASES;
exit;
```

Then update `backend/.env`:
```env
DATABASE_URL=mysql+pymysql://job_app_user:your_password@localhost:3306/job_auto_apply
```

## Verify Connection

```bash
python -c "from app import create_app, db; from config import get_config; \
app = create_app(get_config()); app.app_context().push(); \
print('✓ Connected to MySQL!')"
```

## Troubleshooting

**Can't connect?**
```bash
# Check MySQL is running
sudo systemctl status mysql

# Check user privileges
mysql -u root -p -e "SELECT User, Host FROM mysql.user;"
```

**Access denied?**
- Verify username and password in `.env`
- Check user has correct privileges

**Unknown database?**
- Run `mysql_setup.sql` again
- Or manually create database

## Backup Database

```bash
# Create backup
mysqldump -u job_app_user -p job_auto_apply > backup.sql

# Restore from backup
mysql -u job_app_user -p job_auto_apply < backup.sql
```

## Switch Back to SQLite

If needed, just change `.env`:
```env
DATABASE_URL=sqlite:///job_auto_apply.db
```

---

For detailed guide, see `MySQL_Integration_Guide.docx`

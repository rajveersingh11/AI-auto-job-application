"""
MySQL Configuration and Setup Script
This script helps you configure MySQL for the AI Job Auto-Apply System
"""

import os
import sys
import getpass
import subprocess

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")

def print_step(step_num, text):
    """Print step number and description"""
    print(f"\n{'='*70}")
    print(f"STEP {step_num}: {text}")
    print("="*70)

def check_mysql_installed():
    """Check if MySQL is installed"""
    try:
        result = subprocess.run(['mysql', '--version'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ MySQL is installed:", result.stdout.strip())
            return True
        return False
    except FileNotFoundError:
        return False

def generate_env_file(db_config):
    """Generate .env file with MySQL configuration"""
    env_content = f"""# Database Configuration
DATABASE_URL=mysql+pymysql://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['database']}

# Alternative format (if using mysqlclient instead of pymysql)
# DATABASE_URL=mysql://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['database']}

# Flask Configuration
SECRET_KEY={os.urandom(24).hex()}
DEBUG=True
FLASK_ENV=development

# JWT Configuration
JWT_SECRET_KEY={os.urandom(32).hex()}
JWT_ACCESS_TOKEN_EXPIRES=86400

# File Upload
UPLOAD_FOLDER=../data/resumes
MAX_FILE_SIZE=5242880

# ML Engine
ML_MODEL_PATH=../ml_engine/models
SIMILARITY_THRESHOLD=0.6

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
"""
    
    with open('backend/.env', 'w') as f:
        f.write(env_content)
    
    print("✓ Created backend/.env file with MySQL configuration")

def generate_mysql_setup_sql(db_config):
    """Generate SQL script to create database and user"""
    sql_content = f"""-- MySQL Setup Script for AI Job Auto-Apply System
-- Run this as MySQL root user

-- Create database
CREATE DATABASE IF NOT EXISTS {db_config['database']} 
    CHARACTER SET utf8mb4 
    COLLATE utf8mb4_unicode_ci;

-- Create user (if not exists)
CREATE USER IF NOT EXISTS '{db_config['user']}'@'{db_config['host']}' 
    IDENTIFIED BY '{db_config['password']}';

-- Grant privileges
GRANT ALL PRIVILEGES ON {db_config['database']}.* 
    TO '{db_config['user']}'@'{db_config['host']}';

-- Flush privileges
FLUSH PRIVILEGES;

-- Show databases
SHOW DATABASES;

-- Use the database
USE {db_config['database']};

-- Show that database is empty (will be populated by Flask-Migrate)
SHOW TABLES;
"""
    
    with open('mysql_setup.sql', 'w') as f:
        f.write(sql_content)
    
    print("✓ Created mysql_setup.sql")
    return 'mysql_setup.sql'

def update_requirements():
    """Add MySQL dependencies to requirements.txt"""
    mysql_packages = """
# MySQL Database Support
pymysql==1.1.0
cryptography==41.0.7
mysqlclient==2.2.1  # Optional: faster but requires MySQL dev libraries
"""
    
    # Read existing requirements
    with open('backend/requirements.txt', 'r') as f:
        existing = f.read()
    
    # Add MySQL packages if not already present
    if 'pymysql' not in existing:
        with open('backend/requirements.txt', 'a') as f:
            f.write(mysql_packages)
        print("✓ Added MySQL packages to requirements.txt")
    else:
        print("✓ MySQL packages already in requirements.txt")

def main():
    """Main setup function"""
    
    print_header("MySQL Configuration for AI Job Auto-Apply System")
    
    print("""
This script will help you configure MySQL for your application.

Prerequisites:
- MySQL Server installed and running
- Root access to MySQL (to create database and user)
    """)
    
    # Step 1: Check MySQL
    print_step(1, "Checking MySQL Installation")
    
    if not check_mysql_installed():
        print("""
❌ MySQL not found!

Please install MySQL first:

Ubuntu/Debian:
    sudo apt update
    sudo apt install mysql-server mysql-client
    sudo systemctl start mysql
    sudo mysql_secure_installation

macOS (with Homebrew):
    brew install mysql
    brew services start mysql
    mysql_secure_installation

Windows:
    Download from: https://dev.mysql.com/downloads/installer/
    Run the installer and follow the setup wizard
        """)
        sys.exit(1)
    
    # Step 2: Get database configuration
    print_step(2, "Database Configuration")
    
    print("\nEnter your MySQL configuration:")
    print("(Press Enter for default values shown in brackets)\n")
    
    db_config = {
        'host': input("MySQL Host [localhost]: ").strip() or 'localhost',
        'port': input("MySQL Port [3306]: ").strip() or '3306',
        'database': input("Database Name [job_auto_apply]: ").strip() or 'job_auto_apply',
        'user': input("Database User [job_app_user]: ").strip() or 'job_app_user',
        'password': getpass.getpass("Database Password: ").strip()
    }
    
    if not db_config['password']:
        db_config['password'] = 'your_secure_password_here'
        print("⚠️  Using placeholder password. Please change it!")
    
    print("\n✓ Configuration collected")
    
    # Step 3: Generate files
    print_step(3, "Generating Configuration Files")
    
    sql_file = generate_mysql_setup_sql(db_config)
    generate_env_file(db_config)
    update_requirements()
    
    # Step 4: Instructions
    print_step(4, "Next Steps")
    
    print(f"""
Configuration files created! Now follow these steps:

1. CREATE DATABASE AND USER
   Run the SQL script as MySQL root user:
   
   Method 1 (Direct):
   mysql -u root -p < {sql_file}
   
   Method 2 (Interactive):
   mysql -u root -p
   source {sql_file};
   exit;

2. INSTALL PYTHON DEPENDENCIES
   cd backend
   pip install pymysql cryptography
   
   Optional (for better performance, requires MySQL dev libraries):
   # Ubuntu/Debian
   sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
   pip install mysqlclient
   
   # macOS
   brew install mysql-client
   pip install mysqlclient

3. INITIALIZE DATABASE TABLES
   cd backend
   
   # Initialize Flask-Migrate
   flask db init
   
   # Create migration
   flask db migrate -m "Initial migration"
   
   # Apply migration
   flask db upgrade

4. VERIFY CONNECTION
   python -c "from app import create_app, db; from config import get_config; app = create_app(get_config()); app.app_context().push(); print('✓ Connected to MySQL!')"

5. LOAD DATA
   cd ..
   python scripts/data_integration.py

6. START APPLICATION
   cd backend
   python run.py

Your MySQL connection string:
mysql+pymysql://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['database']}

Configuration saved to: backend/.env
SQL setup script: {sql_file}
    """)
    
    print_header("Setup Complete!")
    print("\n✓ MySQL configuration ready!")
    print("✓ Follow the steps above to complete the setup\n")

if __name__ == '__main__':
    main()

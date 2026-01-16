# Employee Management API - Complete Setup & Deployment Guide

## 📋 Table of Contents

1. [Local Development Setup](#local-development-setup)
2. [Database Configuration](#database-configuration)
3. [Running Tests](#running-tests)
4. [API Testing with Postman](#api-testing-with-postman)
5. [Production Deployment](#production-deployment)
6. [Troubleshooting](#troubleshooting)

---

## Local Development Setup

### Step 1: Prerequisites

Ensure you have:
- Python 3.8 or higher: `python --version`
- pip package manager: `pip --version`
- Virtual environment capability

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Database Migrations

```bash
# Run migrations to create database tables
python manage.py migrate

# Check migration status
python manage.py showmigrations
```

### Step 5: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

**Example:**
```
Username: admin
Email: admin@example.com
Password: AdminPassword123!
```

### Step 6: Start Development Server

```bash
python manage.py runserver
```

**Output:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### Step 7: Access the API

**Browsable API:**
- http://127.0.0.1:8000/api/employees/

**Django Admin:**
- http://127.0.0.1:8000/admin/ (use superuser credentials)

---

## Database Configuration

### SQLite (Default - Development)

Already configured in `settings.py`. Database file: `db.sqlite3`

**Advantages:**
- Zero configuration
- Perfect for development and testing
- Single file storage

**Disadvantages:**
- Not suitable for production with high concurrent users
- Limited to local machine access

### PostgreSQL (Recommended for Production)

#### Install PostgreSQL

**Windows:** Download from https://www.postgresql.org/download/windows/

**macOS:**
```bash
brew install postgresql
```

**Linux (Ubuntu):**
```bash
sudo apt-get install postgresql postgresql-contrib
```

#### Configure Django

1. Install PostgreSQL adapter:
```bash
pip install psycopg2-binary
```

2. Update `habot_project/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'habot_db',
        'USER': 'habot_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

3. Create database and user in PostgreSQL:
```sql
CREATE DATABASE habot_db;
CREATE USER habot_user WITH PASSWORD 'your_password';
ALTER ROLE habot_user SET client_encoding TO 'utf8';
ALTER ROLE habot_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE habot_user SET default_transaction_deferrable TO on;
ALTER ROLE habot_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE habot_db TO habot_user;
```

4. Run migrations:
```bash
python manage.py migrate
```

---

## Running Tests

### Using Django Test Runner

```bash
# Run all tests
python manage.py test employees

# Run with verbose output
python manage.py test employees -v 2

# Run specific test class
python manage.py test employees.tests.EmployeeAPITests

# Run specific test method
python manage.py test employees.tests.EmployeeAPITests.test_create_employee_success
```

### Using Pytest

```bash
# Install pytest-django if not already installed
pip install pytest-django

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest employees/tests.py

# Run with coverage
pip install coverage
coverage run -m pytest
coverage report
coverage html  # Generates HTML coverage report
```

### Test Coverage Report

```bash
coverage run --source='.' manage.py test employees
coverage report -m
coverage html  # Open htmlcov/index.html in browser
```

### Expected Test Results

```
test_create_duplicate_email (employees.tests.EmployeeAPITests) ... ok
test_create_employee_invalid_email (employees.tests.EmployeeAPITests) ... ok
test_create_employee_missing_required_fields (employees.tests.EmployeeAPITests) ... ok
test_create_employee_success (employees.tests.EmployeeAPITests) ... ok
test_delete_employee_success (employees.tests.EmployeeAPITests) ... ok
test_delete_nonexistent_employee (employees.tests.EmployeeAPITests) ... ok
test_employee_creation (employees.tests.EmployeeModelTests) ... ok
test_employee_str (employees.tests.EmployeeModelTests) ... ok
test_email_uniqueness (employees.tests.EmployeeModelTests) ... ok
test_filter_employees_by_department (employees.tests.EmployeeAPITests) ... ok
test_filter_employees_by_role (employees.tests.EmployeeAPITests) ... ok
test_list_employees (employees.tests.EmployeeAPITests) ... ok
test_list_employees_pagination (employees.tests.EmployeeAPITests) ... ok
test_optional_fields (employees.tests.EmployeeModelTests) ... ok
test_partial_update_employee (employees.tests.EmployeeAPITests) ... ok
test_retrieve_employee (employees.tests.EmployeeAPITests) ... ok
test_retrieve_nonexistent_employee (employees.tests.EmployeeAPITests) ... ok
test_unauthenticated_access_forbidden (employees.tests.EmployeeAPITests) ... ok
test_update_employee_duplicate_email (employees.tests.EmployeeAPITests) ... ok
test_update_employee_success (employees.tests.EmployeeAPITests) ... ok
test_date_joined_auto_generation (employees.tests.EmployeeModelTests) ... ok

Ran 21 tests in 0.347s
OK
```

---

## API Testing with Postman

### Import Postman Collection

1. Open Postman
2. Click **Import** button
3. Select **Link** tab
4. Paste this URL (if exported):
   ```
   https://github.com/your-repo/postman_collection.json
   ```
   Or copy the requests manually (see below)

### Create Requests

#### 1. Get JWT Token

**Request:**
```
POST http://127.0.0.1:8000/api/token/
Content-Type: application/json

{
    "username": "admin",
    "password": "AdminPassword123!"
}
```

**Save the access token for subsequent requests**

#### 2. Create Employee

**Request:**
```
POST http://127.0.0.1:8000/api/employees/
Authorization: Bearer <your_access_token>
Content-Type: application/json

{
    "name": "Alice Johnson",
    "email": "alice@habot.com",
    "department": "Engineering",
    "role": "Senior Developer"
}
```

**Expected Status:** 201 Created

#### 3. List Employees

**Request:**
```
GET http://127.0.0.1:8000/api/employees/
Authorization: Bearer <your_access_token>
```

**Expected Status:** 200 OK

#### 4. Filter Employees

**Request:**
```
GET http://127.0.0.1:8000/api/employees/?department=Engineering
Authorization: Bearer <your_access_token>
```

#### 5. Retrieve Employee

**Request:**
```
GET http://127.0.0.1:8000/api/employees/1/
Authorization: Bearer <your_access_token>
```

#### 6. Update Employee

**Request (PUT - full update):**
```
PUT http://127.0.0.1:8000/api/employees/1/
Authorization: Bearer <your_access_token>
Content-Type: application/json

{
    "name": "Alice Johnson",
    "email": "alice@habot.com",
    "department": "Engineering",
    "role": "Principal Engineer"
}
```

**Request (PATCH - partial update):**
```
PATCH http://127.0.0.1:8000/api/employees/1/
Authorization: Bearer <your_access_token>
Content-Type: application/json

{
    "role": "Chief Engineer"
}
```

#### 7. Delete Employee

**Request:**
```
DELETE http://127.0.0.1:8000/api/employees/1/
Authorization: Bearer <your_access_token>
```

**Expected Status:** 204 No Content

---

## Production Deployment

### Checklist Before Deployment

- [ ] Change `SECRET_KEY` in settings.py (generate with `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`)
- [ ] Set `DEBUG = False`
- [ ] Update `ALLOWED_HOSTS` with your domain
- [ ] Use environment variables for sensitive data
- [ ] Switch to PostgreSQL database
- [ ] Set up HTTPS/SSL certificates
- [ ] Configure static file serving
- [ ] Set up logging and monitoring
- [ ] Run full test suite
- [ ] Perform security checks

### Generate New Secret Key

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the output and update `SECRET_KEY` in settings.py

### Environment Variables Setup

Create `.env` file in project root:

```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost:5432/habot_db
ALLOWED_ORIGIN_REGEX_LIST=https://yourdomain.com,https://www.yourdomain.com
```

Install python-decouple:
```bash
pip install python-decouple
```

Update `settings.py`:
```python
from decouple import config

DEBUG = config('DEBUG', default=False, cast=bool)
SECRET_KEY = config('SECRET_KEY')
ALLOWED_HOSTS = config('ALLOWED_HOSTS').split(',')
```

### Deploy with Gunicorn

1. Install Gunicorn:
```bash
pip install gunicorn
```

2. Create `gunicorn_config.py`:
```python
import multiprocessing

bind = "127.0.0.1:8000"
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
worker_connections = 1000
timeout = 30
keepalive = 2
max_requests = 1000
max_requests_jitter = 100
preload_app = True
```

3. Run Gunicorn:
```bash
gunicorn habot_project.wsgi:application --config gunicorn_config.py
```

### Deploy with Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y postgresql-client

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "habot_project.wsgi:application", "--bind", "0.0.0.0:8000"]
```

Create `docker-compose.yml`:
```yaml
version: '3.8'

services:
  postgres:
    image: postgres:13
    environment:
      POSTGRES_DB: habot_db
      POSTGRES_USER: habot_user
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  web:
    build: .
    command: >
      sh -c "python manage.py migrate &&
             python manage.py runserver 0.0.0.0:8000"
    ports:
      - "8000:8000"
    environment:
      DEBUG: 'False'
      DATABASE_URL: postgresql://habot_user:password@postgres:5432/habot_db
    depends_on:
      - postgres
    volumes:
      - .:/app

volumes:
  postgres_data:
```

Deploy:
```bash
docker-compose up -d
```

### Nginx Configuration

Create `nginx.conf`:
```nginx
upstream django {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name yourdomain.com;
    
    location /static/ {
        alias /path/to/habot_project/staticfiles/;
    }
    
    location / {
        proxy_pass http://django;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

### SSL Certificate with Let's Encrypt

```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot certonly --nginx -d yourdomain.com
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'django'"

**Solution:**
```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install requirements
pip install -r requirements.txt
```

### Issue: "psycopg2 error"

**Solution:**
```bash
pip install psycopg2-binary
```

### Issue: "No such table: employees_employee"

**Solution:**
```bash
python manage.py migrate
```

### Issue: "CSRF verification failed"

**Solution (for API):**
Ensure you're using JWT tokens in Authorization header:
```
Authorization: Bearer <token>
```

### Issue: "Port 8000 already in use"

**Solution:**
```bash
# Use different port
python manage.py runserver 8001

# Or kill process using port 8000
# Windows: taskkill /F /PID <pid>
# macOS/Linux: kill -9 <pid>
```

### Issue: "Token authentication not working"

**Solution:**
1. Verify token is valid: `curl -X GET http://127.0.0.1:8000/api/employees/ -H "Authorization: Bearer <token>"`
2. Get new token: `curl -X POST http://127.0.0.1:8000/api/token/ -d "username=admin&password=password"`
3. Check `REST_FRAMEWORK` settings in `settings.py`

---

## Performance Optimization

### Add Database Indexes

Already configured in `models.py`:
```python
indexes = [
    models.Index(fields=['email']),
    models.Index(fields=['department']),
]
```

### Enable Query Caching

Install Redis:
```bash
pip install django-redis
```

Update `settings.py`:
```python
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}
```

### API Rate Limiting

Install:
```bash
pip install djangorestframework-extensions
```

Configure in `settings.py`:
```python
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour'
    }
}
```

---

## Monitoring & Logging

### Enable Logging

Update `settings.py`:
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': 'error.log',
        },
    },
    'root': {
        'handlers': ['file'],
        'level': 'ERROR',
    },
}
```

---

**Last Updated:** January 15, 2026  
**Status:** Production Ready

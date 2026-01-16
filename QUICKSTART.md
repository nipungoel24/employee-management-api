# Quick Start Guide

## ⚡ 5-Minute Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations
python manage.py migrate

# 3. Create admin user
python manage.py createsuperuser
# Username: admin
# Password: admin123

# 4. Start server
python manage.py runserver

# 5. Get JWT Token (in another terminal)
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

## 🧪 Run Tests

```bash
# Using Django's test runner
python manage.py test employees

# Using Pytest
pytest

# With coverage
coverage run -m pytest
coverage report
```

## 📮 API Quick Test

```bash
# 1. Copy the access token from JWT response
TOKEN="your_access_token_here"

# 2. Create an employee
curl -X POST http://127.0.0.1:8000/api/employees/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","email":"alice@example.com","department":"Engineering"}'

# 3. List employees
curl -X GET http://127.0.0.1:8000/api/employees/ \
  -H "Authorization: Bearer $TOKEN"

# 4. Filter by department
curl -X GET "http://127.0.0.1:8000/api/employees/?department=Engineering" \
  -H "Authorization: Bearer $TOKEN"
```

## 🎯 Project Features

- ✅ JWT Token Authentication
- ✅ CRUD Operations (Create, Read, Update, Delete)
- ✅ Email Uniqueness Validation
- ✅ Pagination (10 items per page)
- ✅ Filtering (Department, Role)
- ✅ 20+ Unit Tests
- ✅ Production-Grade Code
- ✅ Comprehensive Documentation

## 📚 Key Files

| File | Purpose |
|------|---------|
| `habot_project/settings.py` | DRF & JWT configuration |
| `employees/models.py` | Employee model definition |
| `employees/serializers.py` | Data validation |
| `employees/views.py` | API endpoints (ViewSet) |
| `employees/tests.py` | 20+ unit tests |
| `README.md` | Complete API documentation |
| `PRESENTATION_SCRIPT.md` | Video interview script |

## 🔒 Security

- Token-based authentication (JWT)
- Email uniqueness enforced
- CSRF protection enabled
- All endpoints require authentication
- Input validation at multiple levels

## 📊 Database

- SQLite (development) - included
- PostgreSQL (production) - recommended

---

**Status**: Production Ready  
**Last Updated**: January 15, 2026

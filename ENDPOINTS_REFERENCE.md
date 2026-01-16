# 🔗 Employee Management API - Endpoint Reference

## Quick Access Guide

### Base URL
```
http://127.0.0.1:8000/api
```

### Authentication Headers (All endpoints except `/token/`)
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

---

## 🔑 Authentication Endpoints

### 1. Get JWT Token
```http
POST /token/
Content-Type: application/json

{
    "username": "admin",
    "password": "password"
}
```
**Response (200 OK):**
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 2. Refresh Token
```http
POST /token/refresh/
Content-Type: application/json

{
    "refresh": "<refresh_token>"
}
```
**Response (200 OK):**
```json
{
    "access": "<new_access_token>"
}
```

---

## 👥 Employee Endpoints (All require Bearer Token)

### 1. Create Employee
```http
POST /employees/
Authorization: Bearer <token>
Content-Type: application/json

{
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "department": "Engineering",
    "role": "Senior Developer"
}
```
**Response (201 Created):**
```json
{
    "id": 1,
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "department": "Engineering",
    "role": "Senior Developer",
    "date_joined": "2026-01-15T14:23:45.123456Z"
}
```

---

### 2. List Employees
```http
GET /employees/
Authorization: Bearer <token>
```
**Response (200 OK):**
```json
{
    "count": 25,
    "next": "http://127.0.0.1:8000/api/employees/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Alice Johnson",
            "email": "alice@example.com",
            "department": "Engineering",
            "role": "Senior Developer",
            "date_joined": "2026-01-15T14:23:45.123456Z"
        }
    ]
}
```

---

### 3. List with Pagination
```http
GET /employees/?page=2
Authorization: Bearer <token>
```
Navigate pages using `page=1`, `page=2`, etc.

---

### 4. Filter by Department
```http
GET /employees/?department=Engineering
Authorization: Bearer <token>
```

---

### 5. Filter by Role
```http
GET /employees/?role=Developer
Authorization: Bearer <token>
```

---

### 6. Filter by Both
```http
GET /employees/?department=Engineering&role=Developer
Authorization: Bearer <token>
```

---

### 7. Get Single Employee
```http
GET /employees/1/
Authorization: Bearer <token>
```
**Response (200 OK):**
```json
{
    "id": 1,
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "department": "Engineering",
    "role": "Senior Developer",
    "date_joined": "2026-01-15T14:23:45.123456Z"
}
```

**Response (404 Not Found):**
```json
{
    "detail": "Not found."
}
```

---

### 8. Update Employee (Full)
```http
PUT /employees/1/
Authorization: Bearer <token>
Content-Type: application/json

{
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "department": "Engineering",
    "role": "Principal Engineer"
}
```
**Response (200 OK):**
```json
{
    "id": 1,
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "department": "Engineering",
    "role": "Principal Engineer",
    "date_joined": "2026-01-15T14:23:45.123456Z"
}
```

---

### 9. Update Employee (Partial)
```http
PATCH /employees/1/
Authorization: Bearer <token>
Content-Type: application/json

{
    "role": "Chief Engineer"
}
```
**Response (200 OK):**
```json
{
    "id": 1,
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "department": "Engineering",
    "role": "Chief Engineer",
    "date_joined": "2026-01-15T14:23:45.123456Z"
}
```

---

### 10. Delete Employee
```http
DELETE /employees/1/
Authorization: Bearer <token>
```
**Response (204 No Content):**
```
(Empty body)
```

**Response (404 Not Found):**
```json
{
    "detail": "Not found."
}
```

---

## 📊 Response Codes

| Code | Status | Endpoint | Meaning |
|------|--------|----------|---------|
| 200 | OK | GET, PUT, PATCH | Successful read or update |
| 201 | Created | POST | New resource created |
| 204 | No Content | DELETE | Successful deletion (no body) |
| 400 | Bad Request | POST, PUT, PATCH | Invalid data (e.g., duplicate email) |
| 401 | Unauthorized | All (except /token/) | Missing or invalid token |
| 404 | Not Found | GET, PUT, PATCH, DELETE | Resource doesn't exist |
| 500 | Server Error | Any | Internal server error |

---

## 🔍 Error Examples

### Duplicate Email (400 Bad Request)
```http
POST /employees/
```
```json
{
    "email": ["An employee with this email already exists."]
}
```

### Missing Required Field (400 Bad Request)
```http
POST /employees/
```
```json
{
    "name": ["This field is required."]
}
```

### No Authentication (401 Unauthorized)
```http
GET /employees/
```
```json
{
    "detail": "Authentication credentials were not provided."
}
```

### Invalid Token (401 Unauthorized)
```http
GET /employees/
Authorization: Bearer invalid_token
```
```json
{
    "detail": "Given token not valid for any token type"
}
```

### Not Found (404 Not Found)
```http
GET /employees/999/
```
```json
{
    "detail": "Not found."
}
```

---

## 🧪 cURL Examples

### Get Token
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'
```

### Create Employee
```bash
curl -X POST http://127.0.0.1:8000/api/employees/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "name":"Alice",
    "email":"alice@example.com",
    "department":"Engineering",
    "role":"Developer"
  }'
```

### List Employees
```bash
curl -X GET http://127.0.0.1:8000/api/employees/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

### Filter by Department
```bash
curl -X GET "http://127.0.0.1:8000/api/employees/?department=Engineering" \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

### Get Employee
```bash
curl -X GET http://127.0.0.1:8000/api/employees/1/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

### Update Employee
```bash
curl -X PUT http://127.0.0.1:8000/api/employees/1/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..." \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","email":"alice@example.com","role":"Senior Developer"}'
```

### Delete Employee
```bash
curl -X DELETE http://127.0.0.1:8000/api/employees/1/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

---

## 📋 Field Reference

| Field | Type | Required | Unique | Constraints |
|-------|------|----------|--------|-------------|
| id | Integer | No (auto) | Yes | Read-only, auto-generated |
| name | String | Yes | No | Max 255 chars |
| email | Email | Yes | Yes | Valid email format |
| department | String | No | No | Max 100 chars |
| role | String | No | No | Max 100 chars |
| date_joined | DateTime | No (auto) | No | Read-only, auto-generated |

---

## 🔐 Authentication Flow

1. **Get Token:**
   ```
   POST /api/token/
   Body: {"username":"admin","password":"password"}
   ```
   Returns: `{"access": "...", "refresh": "..."}`

2. **Use Access Token:**
   ```
   Header: Authorization: Bearer <access_token>
   ```
   Valid for 60 minutes

3. **Refresh When Expired:**
   ```
   POST /api/token/refresh/
   Body: {"refresh": "<refresh_token>"}
   ```
   Returns new access token

---

## 📚 More Information

- **Complete Setup:** See [README.md](README.md)
- **Quick Setup:** See [QUICKSTART.md](QUICKSTART.md)
- **Full API Spec:** See [API_SPECIFICATION.md](API_SPECIFICATION.md)
- **Deployment:** See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- **Video Demo:** See [PRESENTATION_SCRIPT.md](PRESENTATION_SCRIPT.md)

---

**Last Updated:** January 15, 2026  
**Status:** ✅ Production Ready

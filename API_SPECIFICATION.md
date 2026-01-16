# Employee Management API - OpenAPI Specification

## Overview

The Employee Management API is a RESTful web service for managing employee records. It provides complete CRUD (Create, Read, Update, Delete) operations with JWT token-based authentication, automatic pagination, and advanced filtering capabilities.

**API Version:** 1.0.0  
**Base URL:** `http://localhost:8000/api`  
**Authentication:** JWT Bearer Token  
**Response Format:** JSON

---

## Authentication

### JWT Token Endpoint

All API endpoints (except token endpoints) require JWT authentication. Include the token in the `Authorization` header as a Bearer token.

```
Authorization: Bearer <access_token>
```

#### Obtain Token

**Endpoint:** `POST /token/`

**Request:**
```json
{
    "username": "admin",
    "password": "password"
}
```

**Response:** `200 OK`
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNjM1NTU1NTU1LCJpYXQiOjE2MzU1NTUyNTUsImp0aSI6IjEyMzQ1Njc4OTAiLCJ1c2VyX2lkIjoxfQ.signature",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTYzNjE2MDI1NSwiaWF0IjoxNjM1NTU1MjU1LCJqdGkiOiI5ODc2NTQzMjEwIiwidXNlcl9pZCI6MX0.signature"
}
```

#### Refresh Token

**Endpoint:** `POST /token/refresh/`

**Request:**
```json
{
    "refresh": "<refresh_token>"
}
```

**Response:** `200 OK`
```json
{
    "access": "<new_access_token>"
}
```

---

## Endpoints

### 1. Create Employee

Creates a new employee record.

**Endpoint:** `POST /employees/`

**Authentication:** Required (Bearer Token)

**Request Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**
```json
{
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "department": "Engineering",
    "role": "Senior Developer"
}
```

**Field Validation:**
| Field | Type | Required | Constraints | Example |
|-------|------|----------|-------------|---------|
| name | String | Yes | Max 255 chars, non-empty | "Alice Johnson" |
| email | Email | Yes | Unique, valid email format | "alice@example.com" |
| department | String | No | Max 100 chars | "Engineering" |
| role | String | No | Max 100 chars | "Developer" |

**Success Response:** `201 Created`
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

**Error Responses:**

`400 Bad Request` - Invalid data:
```json
{
    "email": ["An employee with this email already exists."]
}
```

`400 Bad Request` - Missing required field:
```json
{
    "name": ["This field is required."]
}
```

`401 Unauthorized` - Missing or invalid token:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

---

### 2. List Employees

Retrieves a paginated list of employees with optional filtering.

**Endpoint:** `GET /employees/`

**Authentication:** Required (Bearer Token)

**Request Headers:**
```
Authorization: Bearer <access_token>
```

**Query Parameters:**
| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| page | Integer | Page number (default: 1) | `?page=2` |
| department | String | Filter by department | `?department=Engineering` |
| role | String | Filter by role | `?role=Developer` |

**Examples:**
```
GET /employees/                                    # All employees
GET /employees/?page=2                             # Page 2
GET /employees/?department=Engineering             # Filter by department
GET /employees/?role=Developer                     # Filter by role
GET /employees/?department=Engineering&role=Developer  # Multiple filters
```

**Success Response:** `200 OK`
```json
{
    "count": 25,
    "next": "http://localhost:8000/api/employees/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Alice Johnson",
            "email": "alice@example.com",
            "department": "Engineering",
            "role": "Senior Developer",
            "date_joined": "2026-01-15T14:23:45.123456Z"
        },
        {
            "id": 2,
            "name": "Bob Smith",
            "email": "bob@example.com",
            "department": "HR",
            "role": "Manager",
            "date_joined": "2026-01-14T10:15:30.654321Z"
        }
    ]
}
```

**Response Fields:**
- `count`: Total number of employees
- `next`: URL for next page (null if last page)
- `previous`: URL for previous page (null if first page)
- `results`: Array of employee objects

**Pagination:** Default 10 items per page

---

### 3. Retrieve Single Employee

Gets details of a specific employee.

**Endpoint:** `GET /employees/{id}/`

**Authentication:** Required (Bearer Token)

**Path Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| id | Integer | Employee ID |

**Success Response:** `200 OK`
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

**Error Response:** `404 Not Found`
```json
{
    "detail": "Not found."
}
```

---

### 4. Update Employee (Full)

Completely replaces an employee record.

**Endpoint:** `PUT /employees/{id}/`

**Authentication:** Required (Bearer Token)

**Request Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**
```json
{
    "name": "Alice Johnson",
    "email": "alice.johnson@example.com",
    "department": "Engineering",
    "role": "Principal Engineer"
}
```

**Requirements:** All fields must be provided

**Success Response:** `200 OK`
```json
{
    "id": 1,
    "name": "Alice Johnson",
    "email": "alice.johnson@example.com",
    "department": "Engineering",
    "role": "Principal Engineer",
    "date_joined": "2026-01-15T14:23:45.123456Z"
}
```

**Error Responses:**

`400 Bad Request` - Duplicate email:
```json
{
    "email": ["An employee with this email already exists."]
}
```

`404 Not Found` - Employee not found:
```json
{
    "detail": "Not found."
}
```

---

### 5. Update Employee (Partial)

Partially updates an employee record.

**Endpoint:** `PATCH /employees/{id}/`

**Authentication:** Required (Bearer Token)

**Request Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body (any subset of fields):**
```json
{
    "role": "Chief Engineer"
}
```

**Requirements:** Only provided fields are updated

**Success Response:** `200 OK`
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

### 6. Delete Employee

Deletes an employee record.

**Endpoint:** `DELETE /employees/{id}/`

**Authentication:** Required (Bearer Token)

**Success Response:** `204 No Content`
```
(Empty body)
```

**Error Response:** `404 Not Found`
```json
{
    "detail": "Not found."
}
```

---

## HTTP Status Codes

| Code | Status | Use Case |
|------|--------|----------|
| 200 | OK | Successful GET, PUT, PATCH |
| 201 | Created | Successful POST (new resource created) |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Invalid request data, validation errors |
| 401 | Unauthorized | Missing or invalid authentication token |
| 404 | Not Found | Resource not found |
| 500 | Internal Server Error | Server-side error |

---

## Data Models

### Employee Object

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

**Field Descriptions:**

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Auto-generated unique identifier (read-only) |
| name | String | Employee's full name (required, max 255 chars) |
| email | String | Employee's email address (required, unique, max 254 chars) |
| department | String | Department name (optional, max 100 chars) |
| role | String | Job role/title (optional, max 100 chars) |
| date_joined | DateTime | Timestamp of record creation (read-only, ISO 8601 format) |

---

## Error Handling

### Error Response Format

All errors follow a consistent format:

```json
{
    "field_name": ["Error message 1", "Error message 2"],
    "another_field": ["Error message"]
}
```

Or for general errors:

```json
{
    "detail": "Error message"
}
```

### Common Errors

#### Duplicate Email

**Status:** `400 Bad Request`
```json
{
    "email": ["An employee with this email already exists."]
}
```

#### Missing Required Field

**Status:** `400 Bad Request`
```json
{
    "name": ["This field is required."]
}
```

#### Invalid Email Format

**Status:** `400 Bad Request`
```json
{
    "email": ["Enter a valid email address."]
}
```

#### Resource Not Found

**Status:** `404 Not Found`
```json
{
    "detail": "Not found."
}
```

#### Unauthorized Access

**Status:** `401 Unauthorized`
```json
{
    "detail": "Authentication credentials were not provided."
}
```

#### Invalid Token

**Status:** `401 Unauthorized`
```json
{
    "detail": "Given token not valid for any token type"
}
```

---

## Rate Limiting

Currently no rate limiting is enforced. In production, the following limits are recommended:

- **Anonymous Users:** 100 requests/hour
- **Authenticated Users:** 1000 requests/hour

---

## Pagination

Default pagination returns 10 items per page.

**Response Format:**
```json
{
    "count": 25,
    "next": "http://localhost:8000/api/employees/?page=2",
    "previous": null,
    "results": [...]
}
```

**Navigation:**
- Access page N: `?page=N`
- Last page indicated by `"next": null`
- First page indicated by `"previous": null`

---

## Filtering

Supports filtering by multiple fields:

**By Department:**
```
GET /api/employees/?department=Engineering
```

**By Role:**
```
GET /api/employees/?role=Developer
```

**Multiple Filters:**
```
GET /api/employees/?department=Engineering&role=Developer
```

Filters are case-sensitive and support exact matching.

---

## Examples

### cURL Examples

**Get Token:**
```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'
```

**Create Employee:**
```bash
curl -X POST http://localhost:8000/api/employees/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "name":"Alice",
    "email":"alice@example.com",
    "department":"Engineering"
  }'
```

**List Employees:**
```bash
curl -X GET http://localhost:8000/api/employees/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

**Filter Employees:**
```bash
curl -X GET "http://localhost:8000/api/employees/?department=Engineering" \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

**Update Employee:**
```bash
curl -X PUT http://localhost:8000/api/employees/1/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "name":"Alice",
    "email":"alice@example.com",
    "department":"Engineering",
    "role":"Senior Developer"
  }'
```

**Delete Employee:**
```bash
curl -X DELETE http://localhost:8000/api/employees/1/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
```

### Python Requests Examples

```python
import requests

BASE_URL = "http://localhost:8000/api"

# Get token
response = requests.post(f"{BASE_URL}/token/", json={
    "username": "admin",
    "password": "password"
})
token = response.json()["access"]

headers = {"Authorization": f"Bearer {token}"}

# Create employee
response = requests.post(f"{BASE_URL}/employees/", 
    headers=headers,
    json={
        "name": "Alice",
        "email": "alice@example.com",
        "department": "Engineering"
    }
)
print(response.status_code, response.json())

# List employees
response = requests.get(f"{BASE_URL}/employees/", headers=headers)
print(response.json())

# Filter employees
response = requests.get(f"{BASE_URL}/employees/?department=Engineering", 
    headers=headers)
print(response.json())

# Get specific employee
response = requests.get(f"{BASE_URL}/employees/1/", headers=headers)
print(response.json())

# Update employee
response = requests.put(f"{BASE_URL}/employees/1/", 
    headers=headers,
    json={"role": "Senior Developer"}
)
print(response.status_code, response.json())

# Delete employee
response = requests.delete(f"{BASE_URL}/employees/1/", headers=headers)
print(response.status_code)
```

---

## Best Practices

### Authentication
- Always include `Authorization` header with Bearer token
- Tokens expire after 60 minutes; use refresh token to get new access token
- Store tokens securely; don't expose in client-side code

### Pagination
- Always handle `count` field to know total results
- Check `next` field to determine if more pages exist
- Default page size is 10 items

### Error Handling
- Always check HTTP status code
- Parse error response for field-specific error messages
- Implement retry logic for 5xx errors
- Handle 401 errors by requesting new token

### Performance
- Use filtering and pagination to reduce data transfer
- Cache employee data on client side when appropriate
- Batch operations when possible

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-01-15 | Initial release |

---

**Last Updated:** January 15, 2026  
**API Status:** Stable (Production Ready)

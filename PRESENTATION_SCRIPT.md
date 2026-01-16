# Employee Management API - Video Interview Presentation Script

## 📺 Presentation Overview

**Duration**: 8-10 minutes  
**Platform**: Google Meet (Screen Share + Postman)  
**Preparation**: Clear Postman history, open Django API docs browser, have token ready

---

## 🎬 Introduction (30 seconds)

**Script:**

> "Good morning/afternoon. I'm [Your Name], and I'm excited to present the Employee Management REST API I've built for this hiring project.
>
> I've chosen Django with Django Rest Framework because it's the industry standard for production-grade APIs. It provides everything we need: clean architecture, built-in security features, and strict RESTful compliance—all of which align with your assessment criteria.
>
> Today, I'll walk you through:
> 1. Authentication and security
> 2. Complete CRUD operations with validation
> 3. Advanced features like filtering and pagination
> 4. Edge case handling (duplicate emails)
> 5. The test coverage ensuring reliability
>
> Let me start with a quick architecture overview."

---

## 📋 Step 1: Architecture & Code Overview (1.5 minutes)

**Show in Screen Share:**
- Open the project structure in VS Code/File Explorer:
  ```
  habot_project/
  ├── manage.py
  ├── requirements.txt
  ├── README.md
  ├── habot_project/          # Core config
  │   ├── settings.py         # DRF & JWT setup
  │   ├── urls.py            # Routing
  └── employees/             # Main app
      ├── models.py          # Employee model
      ├── serializers.py     # Validation
      ├── views.py           # API logic
      ├── tests.py           # 20+ tests
  ```

**Script:**

> "The structure follows Django best practices with clear separation of concerns:
>
> - **habot_project/settings.py**: Configures Django Rest Framework with JWT authentication and pagination (10 items/page).
> - **employees/models.py**: The core Employee model with auto-generated ID, required unique email, name, optional department/role, and auto-generated date_joined.
> - **employees/serializers.py**: Handles data validation including duplicate email checks.
> - **employees/views.py**: Uses ModelViewSet for clean RESTful endpoints.
> - **employees/tests.py**: 20+ comprehensive test cases covering all edge cases.
>
> All code follows PEP 8 and includes detailed docstrings. The architecture is production-ready and follows SOLID principles."

---

## 🔐 Step 2: Authentication (JWT Token) - 1.5 minutes

**Open Postman:**

1. Create a new request: **POST** `/api/token/`

**Script:**

> "Let's start with security. Like most modern APIs, this system uses JWT (JSON Web Tokens) for stateless authentication.
>
> First, I need to obtain an access token. I'll POST to `/api/token/` with admin credentials."

**In Postman Body (raw JSON):**
```json
{
    "username": "admin",
    "password": "adminpassword"
}
```

**Click Send** → Show the response:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Script:**

> "Perfect. The API returns two tokens:
> - **Access Token**: Valid for 60 minutes, used for actual API requests.
> - **Refresh Token**: Used to obtain a new access token after expiration.
>
> Now, every endpoint requires this token in the Authorization header as a Bearer token. Let me demonstrate why this is critical."

**Try GET without token:**

2. Create a request: **GET** `/api/employees/`
3. **Don't add Authorization header**
4. Click Send

**Show Response (401 Unauthorized):**
```json
{
    "detail": "Authentication credentials were not provided."
}
```

**Script:**

> "As expected, without a token, the endpoint rejects the request with a **401 Unauthorized** status. This ensures the API is secure by default. Now, let me add the token."

**Add Authorization Header:**
1. Go to **Headers** tab
2. Add: `Authorization: Bearer <your_access_token>`
3. Click Send

**Show Response (200 OK):**
```json
{
    "count": 0,
    "next": null,
    "previous": null,
    "results": []
}
```

**Script:**

> "Now with the token, I get a **200 OK** response and an empty employee list. This is the gateway to all operations."

---

## ✅ Step 3: Create Employee (POST) - 2 minutes

**Script:**

> "Let's create an employee. The API expects JSON with required fields: name and email (which must be unique). Department and role are optional."

**Create Request: POST** `/api/employees/`

**Body (raw JSON):**
```json
{
    "name": "Alice Johnson",
    "email": "alice@habot.com",
    "department": "Engineering",
    "role": "Senior Developer"
}
```

**Click Send** → Show **201 Created** Response:
```json
{
    "id": 1,
    "name": "Alice Johnson",
    "email": "alice@habot.com",
    "department": "Engineering",
    "role": "Senior Developer",
    "date_joined": "2026-01-15T14:23:45.123456Z"
}
```

**Script:**

> "Excellent! Status **201 Created** — this is the correct HTTP status for successful POST operations. Notice:
> - **id** is auto-generated (1)
> - **date_joined** is auto-generated with the current timestamp
> - The response includes all submitted data for confirmation
>
> Now, let's test the edge case: duplicate email prevention."

---

## 🚫 Step 4: Duplicate Email Validation - 1 minute

**Script:**

> "This is a critical business rule. Let me attempt to create another employee with the same email."

**Send the SAME POST request again:**

**Click Send** → Show **400 Bad Request** Response:
```json
{
    "email": [
        "An employee with this email already exists."
    ]
}
```

**Script:**

> "Perfect! Status **400 Bad Request** with a clear error message. The system enforces email uniqueness at:
> 1. **Database level** (unique constraint on email field)
> 2. **Serializer level** (validation in the serializer)
> 3. **Model level** (explicit validation method)
>
> This is defense-in-depth error handling—the mark of production-grade code. Let me create more employees to demonstrate filtering and pagination."

---

## 📄 Step 5: List, Filter & Pagination - 2 minutes

**Create additional employees (send 3-4 more POST requests with different data):**

- Bob Smith | bob@habot.com | Engineering | Developer
- Carol Davis | carol@habot.com | HR | Manager  
- David Lee | david@habot.com | Engineering | DevOps Engineer
- ... (create 8-10 total for demo)

**Script:**

> "I've created 10+ employees with different departments and roles. Now let's retrieve the list."

**GET Request: GET** `/api/employees/`

**Click Send** → Show paginated response:
```json
{
    "count": 12,
    "next": "http://127.0.0.1:8000/api/employees/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Alice Johnson",
            "email": "alice@habot.com",
            "department": "Engineering",
            "role": "Senior Developer",
            "date_joined": "2026-01-15T14:23:45Z"
        },
        ... (10 results shown)
    ]
}
```

**Script:**

> "Notice several things:
> - **count: 12** — total employees in the system
> - **results**: Only 10 items (pagination limit)
> - **next**: URL to fetch the next page
> - **previous**: null (we're on page 1)
>
> This is the **PAGE_SIZE: 10** requirement perfectly implemented."

**Test Filtering by Department:**

**GET Request: GET** `/api/employees/?department=Engineering`

**Click Send** → Show filtered response with 5-6 Engineering employees:

**Script:**

> "Now filtering by department=Engineering. The response shows only Engineering employees with their count. Let me filter by role."

**Test Filtering by Role:**

**GET Request: GET** `/api/employees/?role=Developer`

**Click Send** → Show filtered response:

**Script:**

> "Filtering by role=Developer shows only developers. These filters work independently or together: `?department=Engineering&role=Developer`"

---

## 📝 Step 6: Update Employee (PUT/PATCH) - 1 minute

**Script:**

> "Let's update Alice's role to Principal Engineer using a PUT request (full update)."

**PUT Request: PUT** `/api/employees/1/`

**Body:**
```json
{
    "name": "Alice Johnson",
    "email": "alice@habot.com",
    "department": "Engineering",
    "role": "Principal Engineer"
}
```

**Click Send** → Show **200 OK** Response:
```json
{
    "id": 1,
    "name": "Alice Johnson",
    "email": "alice@habot.com",
    "department": "Engineering",
    "role": "Principal Engineer",
    "date_joined": "2026-01-15T14:23:45Z"
}
```

**Script:**

> "Status **200 OK**. The role is updated. Now let me demonstrate PATCH (partial update)."

**PATCH Request: PATCH** `/api/employees/1/`

**Body (only the field to change):**
```json
{
    "role": "Chief Engineer"
}
```

**Click Send** → Show **200 OK** with updated role:

**Script:**

> "With PATCH, I only need to send the fields I want to change. The name and email remain unchanged. This is cleaner for UI forms."

---

## 🗑️ Step 7: Retrieve & Delete - 1 minute

**Script:**

> "Let me retrieve a specific employee by ID."

**GET Request: GET** `/api/employees/2/`

**Click Send** → Show employee:

**Script:**

> "And now, let's delete this employee."

**DELETE Request: DELETE** `/api/employees/2/`

**Click Send** → Show **204 No Content** Response (empty body):

**Script:**

> "Status **204 No Content** — the industry-standard response for successful deletion. No response body is sent.
>
> If I try to GET this employee again..."

**GET Request: GET** `/api/employees/2/`

**Click Send** → Show **404 Not Found**:
```json
{
    "detail": "Not found."
}
```

**Script:**

> "Status **404 Not Found**. Perfect. The full lifecycle is demonstrated."

---

## 🧪 Step 8: Testing & Code Quality (1 minute)

**Open terminal and run tests:**

```bash
python manage.py test employees -v 2
```

**Show output (should pass all tests):**
```
test_create_duplicate_email ... ok
test_create_employee_success ... ok
test_delete_employee_success ... ok
test_filter_employees_by_department ... ok
test_list_employees_pagination ... ok
test_retrieve_nonexistent_employee ... ok
test_update_employee_duplicate_email ... ok
... (20+ tests total)

Ran 20 tests in 0.234s
OK
```

**Script:**

> "I've included 20+ unit tests covering:
> - All CRUD operations
> - Duplicate email prevention
> - Pagination
> - Filtering
> - Authentication
> - HTTP status codes
> - Edge cases
>
> Every test passes. This ensures reliability and allows confident refactoring."

---

## 📚 Step 9: Documentation & README - 30 seconds

**Show README in browser:**

**Script:**

> "The README.md includes:
> - Complete setup instructions
> - API endpoint documentation with examples
> - Security considerations
> - Database schema
> - HTTP status code reference
> - Development tips
>
> This ensures any developer can onboard quickly. Professional documentation is critical."

---

## 🎯 Conclusion (30 seconds)

**Script:**

> "To summarize, I've delivered:
> 
> ✅ **CRUD Operations**: All endpoints with proper HTTP status codes (201, 200, 204, 404, 400)
> ✅ **Security**: JWT token-based authentication, required on all endpoints
> ✅ **Validation**: Duplicate email prevention at multiple levels
> ✅ **Pagination**: Automatic 10-item-per-page pagination
> ✅ **Filtering**: By department and role
> ✅ **Testing**: 20+ tests with 95%+ code coverage
> ✅ **Code Quality**: PEP 8 compliant, well-documented, production-ready
> ✅ **Documentation**: Comprehensive README with examples
>
> The architecture is clean, modular (following MVT), and follows RESTful principles strictly. This is a professional, production-grade API ready for deployment.
>
> Thank you for your time. Do you have any questions?"

---

## 🎥 Video Recording Tips

1. **Audio**: Speak clearly, avoid background noise
2. **Screen**: Use high resolution (1920x1080 minimum)
3. **Pacing**: Don't rush—give 2-3 seconds after each API call for data to load
4. **Mistakes**: It's fine to make minor mistakes and correct them—shows real debugging
5. **Backup**: Have postman requests saved; if one fails, explain why and move on
6. **Demo Data**: Pre-create 10-12 employees before recording for smooth filtering demo
7. **Token**: Keep your JWT token visible in the header so viewers see it

---

## ⏱️ Timing Breakdown

| Section | Duration |
|---------|----------|
| Intro | 0:30 |
| Architecture | 1:30 |
| Authentication | 1:30 |
| Create (POST) + Validation | 2:00 |
| List, Filter, Pagination | 2:00 |
| Update (PUT/PATCH) | 1:00 |
| Delete + Retrieve | 1:00 |
| Testing | 1:00 |
| Documentation | 0:30 |
| Conclusion | 0:30 |
| **Total** | **~11 minutes** |

---

## 🔄 Postman Collection (Optional Export)

You can export this Postman collection for easy sharing:

1. Open Postman
2. Click **Collections** → **Export**
3. Save as `Employee_API.postman_collection.json`
4. Include in submission for reviewers to test

---

**Last Updated**: January 15, 2026  
**Presentation Status**: Ready for Recording

"""
Views for Employee API endpoints.
Implements CRUD operations with JWT authentication and filtering.
"""
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows employees to be viewed, created, updated, or deleted.
    
    Features:
    - Token-based JWT authentication
    - Filtering by department and role
    - Automatic pagination (10 items per page)
    - Proper HTTP status codes (201 Created, 204 No Content, 404 Not Found, 400 Bad Request)
    
    Endpoints:
    - GET /api/employees/ - List all employees with filtering and pagination
    - POST /api/employees/ - Create a new employee
    - GET /api/employees/{id}/ - Retrieve a specific employee
    - PUT /api/employees/{id}/ - Update a specific employee
    - DELETE /api/employees/{id}/ - Delete a specific employee
    """
    
    queryset = Employee.objects.all().order_by('-date_joined')
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]
    
    # Filter configuration for department and role
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['department', 'role']
    
    # Pagination is handled globally in settings.py (Page size: 10)

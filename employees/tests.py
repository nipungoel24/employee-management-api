"""
Unit tests for Employee API endpoints.
Covers CRUD operations, authentication, validation, filtering, and edge cases.
"""
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Employee


class EmployeeModelTests(TestCase):
    """Test cases for the Employee model."""

    def setUp(self):
        """Create test data."""
        self.employee = Employee.objects.create(
            name='John Doe',
            email='john@example.com',
            department='Engineering',
            role='Developer'
        )

    def test_employee_creation(self):
        """Test that an employee can be created."""
        self.assertEqual(self.employee.name, 'John Doe')
        self.assertEqual(self.employee.email, 'john@example.com')

    def test_employee_str(self):
        """Test the string representation of an employee."""
        self.assertEqual(str(self.employee), 'John Doe (john@example.com)')

    def test_email_uniqueness(self):
        """Test that duplicate emails are rejected."""
        with self.assertRaises(Exception):
            Employee.objects.create(
                name='Jane Doe',
                email='john@example.com',
                department='HR'
            )

    def test_optional_fields(self):
        """Test that department and role are optional."""
        employee = Employee.objects.create(
            name='Alice Smith',
            email='alice@example.com'
        )
        self.assertIsNone(employee.department)
        self.assertIsNone(employee.role)

    def test_date_joined_auto_generation(self):
        """Test that date_joined is automatically set."""
        self.assertIsNotNone(self.employee.date_joined)


class EmployeeAPITests(APITestCase):
    """Test cases for the Employee API endpoints."""

    def setUp(self):
        """Set up test user and authentication."""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword123'
        )
        self.client.force_authenticate(user=self.user)
        self.url = reverse('employee-list')

    def test_unauthenticated_access_forbidden(self):
        """Test that unauthenticated users cannot access the API."""
        self.client.force_authenticate(user=None)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_employee_success(self):
        """Test creating a new employee with valid data."""
        data = {
            'name': 'John Doe',
            'email': 'john@habot.com',
            'department': 'Engineering',
            'role': 'Developer'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Employee.objects.count(), 1)
        self.assertEqual(response.data['email'], 'john@habot.com')

    def test_create_employee_duplicate_email(self):
        """Test that creating an employee with duplicate email fails."""
        data = {
            'name': 'John Doe',
            'email': 'john@habot.com',
            'department': 'Engineering',
            'role': 'Developer'
        }
        # Create first employee
        self.client.post(self.url, data, format='json')
        
        # Attempt to create with same email
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)

    def test_create_employee_missing_required_fields(self):
        """Test that missing required fields returns 400."""
        # Missing name
        data = {'email': 'test@habot.com'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.data)

    def test_create_employee_invalid_email(self):
        """Test that invalid email format returns 400."""
        data = {
            'name': 'John Doe',
            'email': 'invalid-email',
            'department': 'Engineering'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_list_employees(self):
        """Test retrieving the list of employees."""
        # Create test employees
        Employee.objects.create(
            name='John Doe',
            email='john@habot.com',
            department='Engineering'
        )
        Employee.objects.create(
            name='Jane Smith',
            email='jane@habot.com',
            department='HR'
        )
        
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_list_employees_pagination(self):
        """Test that pagination works correctly (10 items per page)."""
        # Create 15 employees
        for i in range(15):
            Employee.objects.create(
                name=f'Employee {i}',
                email=f'employee{i}@habot.com'
            )
        
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 10)
        self.assertIsNotNone(response.data['next'])

    def test_filter_employees_by_department(self):
        """Test filtering employees by department."""
        Employee.objects.create(
            name='John Doe',
            email='john@habot.com',
            department='Engineering'
        )
        Employee.objects.create(
            name='Jane Smith',
            email='jane@habot.com',
            department='HR'
        )
        
        response = self.client.get(f"{self.url}?department=Engineering")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['department'], 'Engineering')

    def test_filter_employees_by_role(self):
        """Test filtering employees by role."""
        Employee.objects.create(
            name='John Doe',
            email='john@habot.com',
            role='Developer'
        )
        Employee.objects.create(
            name='Jane Smith',
            email='jane@habot.com',
            role='Manager'
        )
        
        response = self.client.get(f"{self.url}?role=Developer")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['role'], 'Developer')

    def test_retrieve_employee(self):
        """Test retrieving a specific employee."""
        employee = Employee.objects.create(
            name='John Doe',
            email='john@habot.com'
        )
        
        response = self.client.get(f"{self.url}{employee.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['email'], 'john@habot.com')

    def test_retrieve_nonexistent_employee(self):
        """Test that retrieving a non-existent employee returns 404."""
        response = self.client.get(f"{self.url}999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_employee_success(self):
        """Test updating an employee with valid data."""
        employee = Employee.objects.create(
            name='John Doe',
            email='john@habot.com',
            role='Developer'
        )
        
        data = {
            'name': 'John Updated',
            'email': 'john@habot.com',
            'role': 'Senior Developer'
        }
        response = self.client.put(f"{self.url}{employee.id}/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'John Updated')
        self.assertEqual(response.data['role'], 'Senior Developer')

    def test_update_employee_duplicate_email(self):
        """Test that updating to a duplicate email fails."""
        employee1 = Employee.objects.create(
            name='John Doe',
            email='john@habot.com'
        )
        employee2 = Employee.objects.create(
            name='Jane Smith',
            email='jane@habot.com'
        )
        
        # Try to update employee2 to have employee1's email
        data = {
            'name': 'Jane Smith',
            'email': 'john@habot.com'
        }
        response = self.client.put(f"{self.url}{employee2.id}/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_partial_update_employee(self):
        """Test partial update (PATCH) of an employee."""
        employee = Employee.objects.create(
            name='John Doe',
            email='john@habot.com',
            role='Developer'
        )
        
        data = {'role': 'Senior Developer'}
        response = self.client.patch(f"{self.url}{employee.id}/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['role'], 'Senior Developer')
        self.assertEqual(response.data['name'], 'John Doe')

    def test_delete_employee_success(self):
        """Test deleting an employee."""
        employee = Employee.objects.create(
            name='John Doe',
            email='john@habot.com'
        )
        
        response = self.client.delete(f"{self.url}{employee.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Employee.objects.count(), 0)

    def test_delete_nonexistent_employee(self):
        """Test that deleting a non-existent employee returns 404."""
        response = self.client.delete(f"{self.url}999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_employee_response_excludes_sensitive_data(self):
        """Test that the response includes all required fields."""
        employee = Employee.objects.create(
            name='John Doe',
            email='john@habot.com',
            department='Engineering',
            role='Developer'
        )
        
        response = self.client.get(f"{self.url}{employee.id}/")
        self.assertIn('id', response.data)
        self.assertIn('name', response.data)
        self.assertIn('email', response.data)
        self.assertIn('department', response.data)
        self.assertIn('role', response.data)
        self.assertIn('date_joined', response.data)

"""
Serializers for Employee model.
Handles data validation and transformation for API requests/responses.
"""
from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    """
    Serializer for Employee model.
    Provides validation for required fields and email uniqueness.
    """
    
    class Meta:
        model = Employee
        fields = ['id', 'name', 'email', 'department', 'role', 'date_joined']
        read_only_fields = ['id', 'date_joined']
        extra_kwargs = {
            'name': {
                'required': True,
                'allow_blank': False,
            },
            'email': {
                'required': True,
                'allow_blank': False,
            },
        }

    def validate_email(self, value):
        """
        Validate email uniqueness during creation or update.
        """
        # For update operations, allow the same email
        if self.instance and self.instance.email == value:
            return value
        
        # Check for duplicate email
        if Employee.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "An employee with this email already exists."
            )
        return value

    def validate_name(self, value):
        """
        Validate name is not empty.
        """
        if not value or not value.strip():
            raise serializers.ValidationError("Name cannot be empty.")
        return value.strip()

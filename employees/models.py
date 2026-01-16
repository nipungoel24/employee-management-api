"""
Employee model for managing employee records.
"""
from django.db import models


class Employee(models.Model):
    """
    Employee model with required and optional fields.
    Implements strict validation for email uniqueness.
    """
    
    # Auto-generated id (Django default primary key)
    name = models.CharField(
        max_length=255,
        help_text="Employee's full name"
    )
    
    email = models.EmailField(
        unique=True,
        help_text="Employee's email address (must be unique)"
    )
    
    department = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Department assignment (optional)"
    )
    
    role = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="Job role (optional)"
    )
    
    # Auto-generated timestamp
    date_joined = models.DateTimeField(
        auto_now_add=True,
        help_text="Date when employee record was created"
    )

    class Meta:
        ordering = ['-date_joined']
        verbose_name = "Employee"
        verbose_name_plural = "Employees"
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['department']),
        ]

    def __str__(self):
        return f"{self.name} ({self.email})"

"""
Django admin configuration for Employee model.
"""
from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    """
    Admin interface for managing employees.
    """
    list_display = ['name', 'email', 'department', 'role', 'date_joined']
    search_fields = ['name', 'email', 'department', 'role']
    list_filter = ['department', 'role', 'date_joined']
    readonly_fields = ['date_joined', 'id']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('id', 'name', 'email')
        }),
        ('Employment Details', {
            'fields': ('department', 'role')
        }),
        ('Metadata', {
            'fields': ('date_joined',),
            'classes': ('collapse',)
        }),
    )

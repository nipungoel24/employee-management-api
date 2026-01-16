"""
Initial migration for Employee model.
"""
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Employee',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(help_text="Employee's full name", max_length=255)),
                ('email', models.EmailField(help_text="Employee's email address (must be unique)", max_length=254, unique=True)),
                ('department', models.CharField(blank=True, help_text='Department assignment (optional)', max_length=100, null=True)),
                ('role', models.CharField(blank=True, help_text='Job role (optional)', max_length=100, null=True)),
                ('date_joined', models.DateTimeField(auto_now_add=True, help_text='Date when employee record was created')),
            ],
            options={
                'verbose_name': 'Employee',
                'verbose_name_plural': 'Employees',
                'ordering': ['-date_joined'],
            },
        ),
        migrations.AddIndex(
            model_name='employee',
            index=models.Index(fields=['email'], name='employees_e_email_idx'),
        ),
        migrations.AddIndex(
            model_name='employee',
            index=models.Index(fields=['department'], name='employees_e_depart_idx'),
        ),
    ]

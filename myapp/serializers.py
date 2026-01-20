"""
Serializers for Student model validation and serialization.
"""
import re
from django.core.exceptions import ValidationError
from django.core.validators import validate_email


class StudentSerializer:
    """Serializer for Student model."""
    
    @staticmethod
    def validate(data):
        """Validate student data."""
        errors = {}
        
        # Validate name
        name = data.get('name', '').strip()
        if not name:
            errors['name'] = 'Name field cannot be empty.'
        
        # Validate age
        age = data.get('age')
        if age is None:
            errors['age'] = 'Age field is required.'
        elif not isinstance(age, int) or age <= 0:
            errors['age'] = 'Age must be a positive integer.'
        
        # Validate email
        email = data.get('email', '').strip()
        if not email:
            errors['email'] = 'Email field cannot be empty.'
        else:
            try:
                validate_email(email)
            except ValidationError:
                errors['email'] = 'Email must be a valid email address.'
        
        if errors:
            raise ValueError(errors)
        
        return {
            'name': name,
            'age': age,
            'email': email,
        }
    
    @staticmethod
    def to_dict(student):
        """Convert Student instance to dictionary."""
        return {
            'id': student.id,
            'name': student.name,
            'age': student.age,
            'email': student.email,
            'created_at': student.created_at.isoformat() + 'Z',
        }


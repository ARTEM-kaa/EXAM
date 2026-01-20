"""
Integration tests for the application.
"""
from django.test import TestCase, Client
from django.urls import reverse
from .models import Student


class HealthCheckTest(TestCase):
    """Integration test for empty endpoint with 200 response code."""
    
    def setUp(self):
        self.client = Client()
    
    def test_health_check_endpoint(self):
        """Test that health check endpoint returns 200."""
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)


class StudentAPITest(TestCase):
    """Integration tests for Student CRUD API."""
    
    def setUp(self):
        self.client = Client()
        self.student_data = {
            'name': 'Иван Иванов',
            'age': 20,
            'email': 'ivan@example.com'
        }
    
    def test_create_student(self):
        """Test POST /students - Create student."""
        response = self.client.post(
            '/students',
            data=self.student_data,
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data['name'], self.student_data['name'])
        self.assertEqual(data['age'], self.student_data['age'])
        self.assertEqual(data['email'], self.student_data['email'])
        self.assertIn('id', data)
        self.assertIn('created_at', data)
    
    def test_create_student_validation_errors(self):
        """Test POST /students with invalid data."""
        invalid_data = {
            'name': '',
            'age': -5,
            'email': 'invalid-email'
        }
        response = self.client.post(
            '/students',
            data=invalid_data,
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('errors', response.json())
    
    def test_get_all_students(self):
        """Test GET /students - Get all students."""
        # Create a student first
        Student.objects.create(**self.student_data)
        
        response = self.client.get('/students')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], self.student_data['name'])
    
    def test_get_student_by_id(self):
        """Test GET /students/{id} - Get student by id."""
        student = Student.objects.create(**self.student_data)
        
        response = self.client.get(f'/students/{student.id}')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['id'], student.id)
        self.assertEqual(data['name'], self.student_data['name'])
    
    def test_get_student_not_found(self):
        """Test GET /students/{id} with non-existent id."""
        response = self.client.get('/students/999')
        self.assertEqual(response.status_code, 404)
    
    def test_update_student(self):
        """Test PUT /students/{id} - Update student."""
        student = Student.objects.create(**self.student_data)
        
        update_data = {
            'name': 'Иван Иванович',
            'age': 21,
            'email': 'ivan_updated@example.com'
        }
        
        response = self.client.put(
            f'/students/{student.id}',
            data=update_data,
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['name'], update_data['name'])
        self.assertEqual(data['age'], update_data['age'])
        self.assertEqual(data['email'], update_data['email'])
    
    def test_update_student_not_found(self):
        """Test PUT /students/{id} with non-existent id."""
        update_data = {
            'name': 'Test',
            'age': 25,
            'email': 'test@example.com'
        }
        response = self.client.put(
            '/students/999',
            data=update_data,
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 404)
    
    def test_update_student_validation_errors(self):
        """Test PUT /students/{id} with invalid data."""
        student = Student.objects.create(**self.student_data)
        
        invalid_data = {
            'name': '',
            'age': -1,
            'email': 'invalid'
        }
        response = self.client.put(
            f'/students/{student.id}',
            data=invalid_data,
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn('errors', response.json())
    
    def test_delete_student(self):
        """Test DELETE /students/{id} - Delete student."""
        student = Student.objects.create(**self.student_data)
        
        response = self.client.delete(f'/students/{student.id}')
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Student.objects.filter(id=student.id).exists())
    
    def test_delete_student_not_found(self):
        """Test DELETE /students/{id} with non-existent id."""
        response = self.client.delete('/students/999')
        self.assertEqual(response.status_code, 404)

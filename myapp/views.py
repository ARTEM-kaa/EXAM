"""
Views for Student CRUD API endpoints.
"""
import json
import logging
from django.http import JsonResponse, HttpResponse, Http404
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.shortcuts import get_object_or_404
from .models import Student
from .serializers import StudentSerializer
from .middleware.latency import measure_latency

logger = logging.getLogger(__name__)


def get_correlation_id(request):
    """Get correlation ID from request."""
    return getattr(request, 'correlation_id', 'unknown')


def log_with_correlation(request, level, message):
    """Log message with correlation ID."""
    correlation_id = get_correlation_id(request)
    extra = {'correlation_id': correlation_id}
    getattr(logger, level)(message, extra=extra)


@method_decorator(csrf_exempt, name='dispatch')
class StudentListView(View):
    """View for listing all students and creating new student."""
    
    @measure_latency
    def get(self, request):
        """GET /students - Get all students."""
        log_with_correlation(request, 'info', 'Fetching all students')
        
        students = Student.objects.all()
        serializer = StudentSerializer()
        data = [serializer.to_dict(student) for student in students]
        
        return JsonResponse(data, safe=False)
    
    @measure_latency
    def post(self, request):
        """POST /students - Create new student."""
        log_with_correlation(request, 'info', 'Creating new student')
        
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            log_with_correlation(request, 'warning', 'Invalid JSON in request body')
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        
        try:
            serializer = StudentSerializer()
            validated_data = serializer.validate(body)
            
            student = Student.objects.create(**validated_data)
            log_with_correlation(request, 'info', f'Student created with id: {student.id}')
            
            return JsonResponse(serializer.to_dict(student), status=201)
        except ValueError as e:
            log_with_correlation(request, 'warning', f'Validation error: {e}')
            errors = e.args[0] if e.args and isinstance(e.args[0], dict) else {'error': str(e)}
            return JsonResponse({'errors': errors}, status=400)
        except Exception as e:
            log_with_correlation(request, 'error', f'Error creating student: {e}')
            return JsonResponse({'error': 'Internal server error'}, status=500)


@method_decorator(csrf_exempt, name='dispatch')
class StudentDetailView(View):
    """View for retrieving, updating a single student."""
    
    @measure_latency
    def get(self, request, student_id):
        """GET /students/{id} - Get student by id."""
        log_with_correlation(request, 'info', f'Fetching student with id: {student_id}')
        
        try:
            student = get_object_or_404(Student, id=student_id)
            serializer = StudentSerializer()
            return JsonResponse(serializer.to_dict(student))
        except Http404:
            log_with_correlation(request, 'warning', f'Student not found with id: {student_id}')
            return JsonResponse({'error': 'Student not found'}, status=404)
        except Exception as e:
            log_with_correlation(request, 'error', f'Error fetching student: {e}')
            return JsonResponse({'error': 'Internal server error'}, status=500)
    
    @measure_latency
    def put(self, request, student_id):
        """PUT /students/{id} - Update student."""
        log_with_correlation(request, 'info', f'Updating student with id: {student_id}')
        
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            log_with_correlation(request, 'warning', 'Invalid JSON in request body')
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        
        try:
            student = get_object_or_404(Student, id=student_id)
            serializer = StudentSerializer()
            validated_data = serializer.validate(body)
            
            student.name = validated_data['name']
            student.age = validated_data['age']
            student.email = validated_data['email']
            student.save()
            
            log_with_correlation(request, 'info', f'Student updated with id: {student.id}')
            return JsonResponse(serializer.to_dict(student))
        except Http404:
            log_with_correlation(request, 'warning', f'Student not found with id: {student_id}')
            return JsonResponse({'error': 'Student not found'}, status=404)
        except ValueError as e:
            log_with_correlation(request, 'warning', f'Validation error: {e}')
            errors = e.args[0] if e.args and isinstance(e.args[0], dict) else {'error': str(e)}
            return JsonResponse({'errors': errors}, status=400)
        except Exception as e:
            log_with_correlation(request, 'error', f'Error updating student: {e}')
            return JsonResponse({'error': 'Internal server error'}, status=500)
    
    @measure_latency
    def delete(self, request, student_id):
        """DELETE /students/{id} - Delete student."""
        log_with_correlation(request, 'info', f'Deleting student with id: {student_id}')
        
        try:
            student = get_object_or_404(Student, id=student_id)
            student.delete()
            log_with_correlation(request, 'info', f'Student deleted with id: {student_id}')
            return HttpResponse(status=204)
        except Http404:
            log_with_correlation(request, 'warning', f'Student not found with id: {student_id}')
            return JsonResponse({'error': 'Student not found'}, status=404)
        except Exception as e:
            log_with_correlation(request, 'error', f'Error deleting student: {e}')
            return JsonResponse({'error': 'Internal server error'}, status=500)


def health_check(request):
    """Health check endpoint for empty endpoint test."""
    return HttpResponse("OK", status=200)

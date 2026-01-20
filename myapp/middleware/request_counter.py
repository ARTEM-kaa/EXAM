"""
Middleware for counting requests by status code.
Counts total requests, 2xx, 4xx, and 5xx responses.
"""
from django.db import ProgrammingError, OperationalError
from myapp.models import RequestCounter


class RequestCounterMiddleware:
    """Middleware for counting the number of requests to the service."""
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        
        # Try to increment counters, but don't fail if table doesn't exist yet
        try:
            # Increment total requests counter
            RequestCounter.increment('total')
            
            # Increment status code specific counter
            status_code = response.status_code
            if 200 <= status_code < 300:
                RequestCounter.increment('2xx')
            elif 400 <= status_code < 500:
                RequestCounter.increment('4xx')
            elif 500 <= status_code < 600:
                RequestCounter.increment('5xx')
        except (ProgrammingError, OperationalError):
            # Table doesn't exist yet, skip counting
            pass
        
        return response


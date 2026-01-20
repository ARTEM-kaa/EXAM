"""
Decorator for calculating Latency of integration requests using Histogram.
Stores latency data in database.
"""
import time
from functools import wraps
from django.db import ProgrammingError, OperationalError
from myapp.models import LatencyHistogram


def measure_latency(func):
    """
    Decorator for measuring latency of integration requests.
    Stores latency in database as histogram data.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        
        # Get request object (for class-based views, it's the second arg after self)
        request = None
        if args:
            # Check if first arg is request (function view) or self (class-based view)
            if hasattr(args[0], 'path') or hasattr(args[0], 'META'):
                request = args[0]
            elif len(args) > 1 and (hasattr(args[1], 'path') or hasattr(args[1], 'META')):
                request = args[1]
        
        try:
            response = func(*args, **kwargs)
            return response
        finally:
            end_time = time.time()
            latency_ms = (end_time - start_time) * 1000  # Convert to milliseconds
            
            # Get endpoint name from request if available
            endpoint = 'unknown'
            if request:
                if hasattr(request, 'path'):
                    endpoint = request.path
                elif hasattr(request, 'resolver_match') and request.resolver_match:
                    endpoint = request.resolver_match.route
            
            # Store latency in database
            try:
                LatencyHistogram.objects.create(
                    endpoint=endpoint,
                    latency_ms=latency_ms
                )
            except (ProgrammingError, OperationalError, Exception):
                # Silently fail if database is not ready or migration not run
                pass
    
    return wrapper


"""
Middleware for Correlation-ID handling.
Creates or retrieves Correlation-ID from request headers and stores it for logger usage.
"""
import uuid
import contextvars

# Context variable for correlation ID
correlation_id_context = contextvars.ContextVar('correlation_id', default='unknown')


class CorrelationIDMiddleware:
    """Middleware that saves or creates a Correlation-ID for subsequent use in the logger."""
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Get Correlation-ID from header or generate new one
        correlation_id = request.META.get('HTTP_X_CORRELATION_ID', str(uuid.uuid4()))
        
        # Store in request for later use
        request.correlation_id = correlation_id
        
        # Set in context variable for logging
        correlation_id_context.set(correlation_id)
        
        response = self.get_response(request)
        
        # Add Correlation-ID to response headers
        response['X-Correlation-ID'] = correlation_id
        
        return response


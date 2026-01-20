"""
Logging filter for Correlation-ID.
"""
import logging
from .middleware.correlation_id import correlation_id_context


class CorrelationIDFilter(logging.Filter):
    """Filter to add correlation_id to log records."""
    
    def filter(self, record):
        """Add correlation_id from context if available."""
        # Get correlation_id from context variable or from record's extra
        if hasattr(record, 'correlation_id'):
            # Already set via extra parameter
            pass
        else:
            # Get from context variable
            record.correlation_id = correlation_id_context.get('unknown')
        return True


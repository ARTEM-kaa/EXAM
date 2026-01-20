from django.db import models
from django.db import transaction


class Student(models.Model):
    """Student model with id, name, age, email, and created_at fields."""
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'students'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.email})"


class RequestCounter(models.Model):
    """Model to store request counters."""
    counter_type = models.CharField(max_length=20, unique=True)
    count = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'request_counters'
    
    @classmethod
    def increment(cls, counter_type):
        """Increment counter atomically."""
        with transaction.atomic():
            counter, created = cls.objects.get_or_create(
                counter_type=counter_type,
                defaults={'count': 0}
            )
            counter.count += 1
            counter.save()


class LatencyHistogram(models.Model):
    """Model to store latency histogram data."""
    endpoint = models.CharField(max_length=255)
    latency_ms = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'latency_histogram'
        indexes = [
            models.Index(fields=['endpoint', 'timestamp']),
        ]

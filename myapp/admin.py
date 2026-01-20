from django.contrib import admin
from .models import Student, RequestCounter, LatencyHistogram


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'email', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email')


@admin.register(RequestCounter)
class RequestCounterAdmin(admin.ModelAdmin):
    list_display = ('counter_type', 'count')
    readonly_fields = ('counter_type', 'count')


@admin.register(LatencyHistogram)
class LatencyHistogramAdmin(admin.ModelAdmin):
    list_display = ('endpoint', 'latency_ms', 'timestamp')
    list_filter = ('endpoint', 'timestamp')
    readonly_fields = ('endpoint', 'latency_ms', 'timestamp')

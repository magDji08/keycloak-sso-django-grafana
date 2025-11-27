from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Administration des tâches."""
    list_display = ['title', 'done', 'user', 'created_at', 'updated_at']
    list_filter = ['done', 'user', 'created_at']
    search_fields = ['title', 'user__username']
    ordering = ['-created_at']

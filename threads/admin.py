from django.contrib import admin
from .models import Thread


@admin.register(Thread)
class ThreadAdmin(admin.ModelAdmin):
    list_display = ['person', 'feedback_preview', 'created_at']
    list_filter = ['created_at']
    search_fields = ['person__username', 'feedback']
    readonly_fields = ['created_at', 'updated_at']
    
    def feedback_preview(self, obj):
        """Show preview of feedback in admin list"""
        return obj.feedback[:50] + '...' if len(obj.feedback) > 50 else obj.feedback
    
    feedback_preview.short_description = 'Feedback'

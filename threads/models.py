from django.db import models
from django.contrib.auth.models import User


class Thread(models.Model):
    """Thread model for anonymous feedback"""
    person = models.ForeignKey(User, on_delete=models.CASCADE, related_name='threads')
    feedback = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Thread by {self.person.username} - {self.created_at.strftime('%Y-%m-%d')}"

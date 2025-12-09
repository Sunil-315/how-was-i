from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Thread


@login_required
def create_thread(request):
    """Create a new feedback thread"""
    if request.method == 'POST':
        feedback = request.POST.get('feedback')
        
        if feedback and len(feedback) <= 1000:
            Thread.objects.create(
                person=request.user,
                feedback=feedback
            )
            messages.success(request, 'Thread created successfully!')
            return redirect('threads:my_threads')
        else:
            messages.error(request, 'Feedback must be between 1 and 1000 characters.')
    
    return render(request, 'threads/create_thread.html')


@login_required
def my_threads(request):
    """List all threads created by the current user"""
    threads = Thread.objects.filter(person=request.user)
    return render(request, 'threads/my_threads.html', {'threads': threads})

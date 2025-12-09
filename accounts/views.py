from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages


def login_view(request):
    """Handle user login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/login.html')


class SignUpForm(UserCreationForm):
    """Custom signup form with TailwindCSS/DaisyUI styling"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add TailwindCSS/DaisyUI classes to all fields
        for field_name in self.fields:
            self.fields[field_name].widget.attrs.update({
                'class': 'input input-bordered input-primary w-full border-2'
            })


def signup_view(request):
    """Handle user registration"""
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            
            # Log the user in automatically after signup
            user = authenticate(username=username, password=password)
            login(request, user)
            
            return redirect('home')
    else:
        form = SignUpForm()
    
    return render(request, 'accounts/signup.html', {'form': form})


def logout_view(request):
    """Handle user logout"""
    logout(request)
    return redirect('home')

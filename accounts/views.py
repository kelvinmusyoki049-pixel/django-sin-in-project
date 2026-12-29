from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def signin_view(request):
    if request.method == 'POST':
        username_input = request.POST.get('username')
        password_input = request.POST.get('password')

        # Queries the SQL database and verifies the hashed password
        user = authenticate(request, username=username_input, password=password_input)

        if user is not None:
            login(request, user) # Starts the user session
            return redirect('dashboard') # Redirect after successful login
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/signin.html')

def dashboard_view(request):
    return render(request, 'accounts/dashboard.html')

def signout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'you have been signed out.')
        return redirect('signin')
    return redirect('dashboard')

# Create your views here.

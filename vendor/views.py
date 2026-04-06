from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import VendorRegistrationForm, VendorLoginForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect('products:list')

    if request.method == 'POST':
        form = VendorRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Welcome, {user.username}! Your vendor account has been created successfully. Please log in.')
            return redirect('vendor:login')
        else:
            messages.error(request, 'Registration failed. Please correct the errors below.')
    else:
        form = VendorRegistrationForm()

    return render(request, 'vendor/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('products:list')

    if request.method == 'POST':
        form = VendorLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}! You have logged in successfully.')
                next_url = request.GET.get('next', 'products:list')
                return redirect(next_url)
            else:
                messages.error(request, 'Invalid username or password. Please try again.')
        else:
            messages.error(request, 'Please fill in all required fields.')
    else:
        form = VendorLoginForm()

    return render(request, 'vendor/login.html', {'form': form})


@login_required
def logout_view(request):
    username = request.user.username
    logout(request)
    messages.success(request, f'Goodbye, {username}! You have been logged out successfully.')
    return redirect('vendor:login')

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User


def home(request):
    return render(request, 'home.html')


def login(request):
    error = None
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        user = authenticate(request, username=email, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
        else:
            error = 'Invalid email or password.'
    return render(request, 'login.html', {'error': error})


def create_account(request):
    error = None
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        if password != confirm_password:
            error = 'Passwords do not match.'
        elif User.objects.filter(email=email).exists():
            error = 'An account with that email already exists.'
        else:
            user = User.objects.create_user(username=email, email=email, password=password,
                                            first_name=first_name, last_name=last_name)
            auth_login(request, user)
            return redirect('home')
    return render(request, 'create_account.html', {'error': error})

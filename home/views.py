import re

from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from .models import Profile


USERNAME_RE = re.compile(r'^[a-zA-Z0-9_]{3,20}$')


def index(request):
    return render(request, 'index.html')


def places(request):
    return render(request, 'places.html')


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
        return render(request, 'login.html', {'error': 'Wrong username or password.'})
    return render(request, 'login.html')


def register(request):
    # Old page, kept so it still loads. The signup form uses signup_api.
    return render(request, 'register.html')


def signup_page(request):
    return render(request, 'home/Register.html')


@require_POST
def signup_api(request):
    if request.POST.get('botcheck'):
        return JsonResponse({'ok': False, 'error': 'Invalid submission.'}, status=400)

    name = request.POST.get('name', '').strip()
    username = request.POST.get('username', '').strip()
    email = request.POST.get('email', '').strip().lower()
    password = request.POST.get('password', '')
    password_confirm = request.POST.get('password_confirm', '')
    terms = request.POST.get('terms')

    errors = {}

    if not name:
        errors['name'] = 'Full name is required.'

    if not USERNAME_RE.match(username):
        errors['username'] = '3-20 characters: letters, numbers, underscore.'
    elif User.objects.filter(username__iexact=username).exists():
        errors['username'] = 'This username is already taken.'

    if not email:
        errors['email'] = 'Email is required.'
    elif User.objects.filter(email__iexact=email).exists():
        errors['email'] = 'An account with this email already exists.'

    if len(password) < 8:
        errors['password'] = 'Password must be at least 8 characters.'
    if password != password_confirm:
        errors['password_confirm'] = 'Passwords do not match.'

    if not terms:
        errors['terms'] = 'You must agree to the terms of service.'

    if errors:
        return JsonResponse({'ok': False, 'errors': errors}, status=400)

    with transaction.atomic():
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=name,
        )
        Profile.objects.create(user=user, full_name=name, agreed_to_terms=True)

    auth_login(request, user)
    return JsonResponse({'ok': True, 'message': 'Account created successfully!'})

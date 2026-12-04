from django.shortcuts import render
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect
import uuid
# Create your views here.

MyUser = get_user_model()

def register(request):
    error = None
    success = None

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        phone = request.POST.get('phone_number', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not all([username, phone, email, password, confirm_password]):
            error = "All fields are required."
        elif MyUser.objects.filter(username__iexact=username).exists():
            error = "Username already taken."
        elif MyUser.objects.filter(email__iexact=email).exists():
            error = "Email already registered."
        elif password != confirm_password:
            error = "Passwords do not match."
        else:
            MyUser.objects.create_user(
                username=username,
                email=email,
                phone_number=phone,
                password=password
            )
            success = "Registration successful!"

    return render(request, 'register.html', {
        'error': error,
        'success': success
    })


def login(request):
    error = None
    success = None
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        user = MyUser.objects.filter(email__iexact=email).first()

        if not email or not password:
            error = "All fields are required."
        elif user is None or not user.check_password(password):
            error = "Invalid email or password."
        else:
            request.session['user_id'] = user.id
            request.session['username'] = user.username
            success = "Logged-in successful!"
            # return redirect('home')

    return render(request, 'login.html', 
    {
        'error': error,
        'success': success
    })


def logout(request):
    request.session.flush()
    return redirect('login')

def resetpwd(request):
    error = None
    success = None

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()

        if not username:
            error = "Please enter your username."

        else:
            user = MyUser.objects.filter(
                username__iexact=username
            ).first()

            if user is None:
                error = "Username not found."
            else:
                user.reset_token = uuid.uuid4()
                user.save(update_fields=['reset_token'])
                success = "Password reset token generated successfully! Username verified. You can proceed with password reset."

    return render(request, 'reset.html', {
        'error': error,
        'success': success
    })


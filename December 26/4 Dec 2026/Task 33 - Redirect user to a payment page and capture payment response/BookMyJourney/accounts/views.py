from django.shortcuts import render
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect
import uuid
from django.core.mail import send_mail
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
import time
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
            
            return redirect('home')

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
            # Find user first
            user = MyUser.objects.filter(
                username__iexact=username
            ).first()

            if user is None:
                error = "Username not found."

            elif not user.email:
                error = "No registered email address found."

            else:
                user.reset_token = uuid.uuid4()
                user.save(update_fields=['reset_token'])

                reset_link = request.build_absolute_uri(
                    f'/reset-password/{user.reset_token}/'
                )

                email_sent = send_mail(
                    'BookMyJourney - Password Reset',
                    f'Hello {user.username},\n\n'
                    f'Reset your password: {reset_link}',
                    None,
                    [user.email]
                )

                if email_sent:
                    success = "Password reset email sent!"
                else:
                    error = "Unable to send email."

    return render(request, 'reset.html', {
        'error': error,
        'success': success
    })


def set_new_password(request, token):
    error = None
    success = None

    user = MyUser.objects.filter(reset_token=token).first()

    if user is None:
        error = "Invalid or expired reset link."

    elif request.method == 'POST':
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not password or not confirm_password:
            error = "All fields are required."

        elif password != confirm_password:
            error = "Passwords do not match."

        else:
            try:
                validate_password(password, user)
            except ValidationError as e:
                error = " ".join(e.messages)
            else:
                user.set_password(password)

                # Clear the reset token
                user.reset_token = None

                user.save(update_fields=['password', 'reset_token'])

                success = "Password changed successfully!"

    return render(request, 'new_password.html', {
        'error': error,
        'success': success
    })
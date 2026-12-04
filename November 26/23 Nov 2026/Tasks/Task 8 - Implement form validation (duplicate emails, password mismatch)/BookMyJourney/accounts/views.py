from django.shortcuts import render
from django.contrib.auth import get_user_model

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
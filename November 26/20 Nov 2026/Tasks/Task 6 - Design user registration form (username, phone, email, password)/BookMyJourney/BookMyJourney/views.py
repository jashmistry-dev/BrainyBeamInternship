from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

    
def about(request):
    return render(request, 'about.html')

    
def packages(request):
    return render(request, 'packages.html')
    

def login(request):
    return render(request, 'login.html')

    
def register(request):
    return render(request, 'register.html')
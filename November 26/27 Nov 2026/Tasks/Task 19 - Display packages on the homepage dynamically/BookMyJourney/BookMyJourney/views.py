from django.shortcuts import render
from accounts.models import TourPackage

def home(request):
    packages = TourPackage.objects.all()
    return render(request, 'home.html',{
        'packages': packages
    })

    
def about(request):
    return render(request, 'about.html')

    
def packages(request):
    return render(request, 'packages.html')
    

def login(request):
    return render(request, 'login.html')

    
def register(request):
    return render(request, 'register.html')
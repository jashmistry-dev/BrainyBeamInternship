from django.shortcuts import render
from accounts.models import TourPackage
from django.shortcuts import render, get_object_or_404



def home(request):
    packages = TourPackage.objects.all()
    return render(request, 'home.html',{
        'packages': packages
    })

    
def about(request):
    return render(request, 'about.html')


def login(request):
    return render(request, 'login.html')

    
def register(request):
    return render(request, 'register.html')

def packages(request):
    search = request.GET.get('location', '')

    packages = TourPackage.objects.all()

    if search:
        packages = packages.filter(
            location__icontains=search
        )

    return render(request, 'packages.html', {
        'packages': packages,
        'search': search
    })

def package_detail(request, package_id):
    package = get_object_or_404(
        TourPackage,
        id=package_id
    )

    return render(request, 'tour_details.html', {
        'package': package
    })
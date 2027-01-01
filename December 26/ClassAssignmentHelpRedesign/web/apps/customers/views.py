from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def login_view(request):
    return HttpResponse("Customer Login Page - Coming Soon")


def register_view(request):
    return HttpResponse("Customer Registration Page - Coming Soon")
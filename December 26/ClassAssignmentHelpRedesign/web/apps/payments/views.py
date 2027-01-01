from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def payments_home(request):
    return HttpResponse("Payments Module - Coming Soon")
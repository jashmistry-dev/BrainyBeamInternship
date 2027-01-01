from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def enquiries_home(request):
    return HttpResponse("Customer Enquiries - Coming Soon")
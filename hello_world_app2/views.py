from django.shortcuts import render
from django.http import HttpResponse

def about(request):
    return HttpResponse("Hello, world!")  # writed my name for the display.

# Create your views here.

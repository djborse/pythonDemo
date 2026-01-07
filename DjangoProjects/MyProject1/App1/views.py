from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def views(config):
    return HttpResponse("My blogs data")

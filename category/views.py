from urllib import request
from django.shortcuts import render

from typing import Any
from unicodedata import name

##to load html file and show it in browser
from django.template import loader 

##to create a view we need to import HttpResponse from django.http and create a function that takes request as parameter and return HttpResponse with the content we want to show in browser
from django.http import HttpResponse

# Create your views here.

def index(request):
    categories = [
        {"id": 1, "name": "Electronics"},
        {"id": 2, "name": "Clothes"},
        {"id": 3, "name": "Books"},
        {"id": 4, "name": "Sports"},
        {"id": 5, "name": "Home"},
    ]

    conext = {
        "cat": categories
    }   

    return render(request, 'category/index.html', conext)

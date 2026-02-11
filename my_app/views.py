from django.shortcuts import render

from django.http import HttpRequest,HttpResponse

def index(request:HttpRequest):
    return HttpResponse("<h1>Salom</h1>")



# Create your views here.

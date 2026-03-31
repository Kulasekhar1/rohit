from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def num1(request):
    return render(request,"metro/index.html")

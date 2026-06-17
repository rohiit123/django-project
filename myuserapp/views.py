from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def homepage(request):
    return render(request,"home.html")

def aboutpage(request):
    return render(request,"about.html")

def contactpage(request):
    return render(request,"contact.html")

def collection(request):
    return render(request,"collection.html")

def contactprocess(request):
    a = int(request.POST["txt1"])
    b = int(request.POST["txt2"])
    c = a + b
    msg = "A value is"," ",a, "B value is "," ",b, "Sum =",c
    return HttpResponse(msg)
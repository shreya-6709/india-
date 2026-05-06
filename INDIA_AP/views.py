from django.shortcuts import render
from django.http import HttpResponse
from .import templates
    
    # Create your views here.
def chittoor(request) :
    user_name="rayalaseema"
    age=12
    context={
        "name":user_name,
        "age":age
        }
    return render (request,"chittor.html",context)
def kadapa(request) :
    response = "<h1> Welcome to kadapa</h1>"
    return HttpResponse(response)
# Create your views here.

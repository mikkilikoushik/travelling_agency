from django.shortcuts import render,HttpResponse
from home.models import User


# Create your views here.

def index(request):
    return render(request,'index.html')
    # return HttpResponse("This is the home page of mysite")

def places (request):
    return render(request,'places.html')

def Suites (request):
    return render(request,"Suites.html")

def login (request):
    return render(request,'login.html')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Create a new user instance
        user = User(username=username, email=email, password=password)
        user.save()
    return render(request,'register.html')


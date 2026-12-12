from django.shortcuts import render,redirect
from .models import Mentor, Schemes, Worker
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .models import Contact
# Create your views here.

def Home(request):
    
    
    if request.method == "POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
  
    
        user=authenticate(request,username=username,password=password)
    
        if user is not None:
            login(request,user)
            return redirect('Home')
    
        else:
            messages.error(request,"Invalid Mobile no or password")
    
    return render(request,'index.html')
    
    


def mentors(request):
    mentor_list=Mentor.objects.all()
    return render (request,'menter.html',{'mentors':mentor_list})

def schemes(request):
    scheme_list=Schemes.objects.all()
    return render (request,'schemes.html',{'schemes':scheme_list})

def workers(request):
    worker_list=Worker.objects.all()
    return render (request,'workers.html',{'Workers':worker_list})

def contact(request):
    return render (request,'contact.html')

# REgister

def register(request):
    if request.method=='POST':
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        
        if User.objects.filter(username=username).exists():
            messages.error(request,'Username already exists')
            return redirect('register')
        
        user=User.objects.create_user(username=username,password=password,email=email)
        user.save()
        messages.success(request,"Account Created Successfully")
        return redirect ('login')
    return render(request,'register.html')

#login
def user_login(request):
    if request.method =="POST":
        username=request.POST['username']
        password=request.POST['password']
        
        user=authenticate(request,username=username,password=password)
        
        if user is not None:
            login (request,user)
            return redirect('Home')
        else:
            messages.error(request,"Invalid Credentials")
            return redirect('login')
    return render(request,'login.html')
    
#LOGOUT
def user_logout(request):
    logout(request)   
    return redirect('Home')

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        return redirect("contact")  # or thankyou page

    return render(request, "contact.html")

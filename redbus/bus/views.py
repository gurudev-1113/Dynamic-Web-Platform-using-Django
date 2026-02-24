from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
 
from .models import Students
from django.contrib.auth.models import User

def hello(request):
    return HttpResponse("<h1><center>Hello Mohit</center></h1>")

def greet(request):
    if request.method == 'POST':
        data = request.POST
        name = data.get('name')
        age = data.get('age')
        email = data.get('email')
        mobile_num = data.get('mobile_num')
        address = data.get('address')

        Students.objects.create(
            name=name,
            age=age,
            email=email,
            mobile_num=mobile_num,
            address=address
        )

        return redirect('/')

    stu = Students.objects.all()

    if request.GET.get('Search'):
        search_value = request.GET.get('Search')
        stu = Students.objects.filter(name__icontains=search_value)

    con = {'hell': stu}
    return render(request, "bus.html", con)


def register_pg(request):
    if request.method == 'POST':
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(
            first_name=fname,
            last_name=lname,
            username=username,
            password=password
        )

        messages.success(request, "Registration successful")
        return redirect('login')

    return render(request, 'register.html')


def login_pg(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, "login.html")

def logout_pg(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login')
def dell(request, id):
    stu = Students.objects.get(id=id)
    stu.delete()
    return redirect('/')

def update(request, id):
    record = Students.objects.get(id=id)

    if request.method == 'POST':
        data = request.POST
        record.name = data.get('name')
        record.age = data.get('age')
        record.email = data.get('email')
        record.mobile_num = data.get('mobile_num')
        record.address = data.get('address')
        record.save()
        return redirect('/')

    context = {'record': record}
    return render(request, 'update.html', context)

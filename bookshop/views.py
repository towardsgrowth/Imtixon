from django.shortcuts import render, redirect
from .models import Book
from django.contrib.auth import login, authenticate

def dashboard(request):
    books = Book.objects.all()
    return render(request, 'bookshop/index.html', context={"books":books})

def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('dashboard')

    return render(request, "bookshop/login.html")

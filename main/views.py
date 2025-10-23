from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('library')  # Success: Go to library page
        else:
            error = "Invalid login or password"
            return render(request, 'main/login.html', {'error': error})
    return render(request, 'main/login.html')


def home(request):
    return render(request, 'main/home.html')

def about(request):
    return render(request, 'main/about.html')

def schools(request):
    return render(request, 'main/schools.html')

def library(request):
    # Example: books = Book.objects.all()[:20]
    # Here we'll use dummy cover images for illustration.
    books = [
        {'title': 'I Like the Rain', 'img': 'image/b1.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b2.jpg'},
        {'title': 'I Like the Rain', 'img': 'image/b3.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b4.jpg'},
         {'title': 'I Like the Rain', 'img': 'image/b1.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b2.jpg'},
        {'title': 'I Like the Rain', 'img': 'image/b3.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b4.jpg'},
         {'title': 'I Like the Rain', 'img': 'image/b1.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b2.jpg'},
        {'title': 'I Like the Rain', 'img': 'image/b3.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b4.jpg'},
         {'title': 'I Like the Rain', 'img': 'image/b1.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b2.jpg'},
        {'title': 'I Like the Rain', 'img': 'image/b3.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b4.jpg'},
         {'title': 'I Like the Rain', 'img': 'image/b1.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b2.jpg'},
        {'title': 'I Like the Rain', 'img': 'image/b3.jpg'},
        {'title': 'Kevin and Katie', 'img': 'image/b4.jpg'},
        # ... Add more book dicts
    ]
    return render(request, 'main/library.html', {'books': books})


def pricing(request):
    return render(request, 'main/pricing.html')


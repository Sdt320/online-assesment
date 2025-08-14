from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import URL
from .forms import URLForm, SignUpForm
from .utils import generate_short_code


def landing(request):
    return render(request, 'shortener/landing.html')


def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'shortener/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Logged in successfully!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'shortener/login.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('landing')


@login_required
def home(request):
    short_url = None
    urls = URL.objects.filter(user=request.user)

    if request.method == 'POST':
        form = URLForm(request.POST)
        if form.is_valid():
            url = form.save(commit=False)
            url.user = request.user
            url.short_code = generate_short_code()
            url.save()
            short_url = request.build_absolute_uri(f'/{url.short_code}')
            messages.success(request, 'URL shortened successfully!')
    else:
        form = URLForm()

    return render(request, 'shortener/home.html', {
        'form': form,
        'short_url': short_url,
        'urls': urls
    })


def redirect_url(request, code):
    url = get_object_or_404(URL, short_code=code)
    url.clicks += 1
    url.save()
    return redirect(url.original_url)
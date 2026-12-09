from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'posts/index.html')

def contact(request):
    return render(request, 'posts/contact.html')

def creation(request):
    return render(request, 'posts/creation.html')

def decoration(request):
    return render(request, 'posts/decoration.html')

def user_login(request):
    return render(request, 'posts/login.html')

def modification(request):
    return render(request, 'posts/modification.html')

def profil(request):
    return render(request, 'posts/profil.html')

def rgpd(request):
    return render(request, 'posts/rgpd.html')

def mentions_legales(request):
    return render(request, 'posts/mentions_legales.html')
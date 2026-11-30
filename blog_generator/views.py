import json

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt
from pytube import YouTube


# Create your views here.
@login_required
def index(request):
    return render(request, 'index.html')

@csrf_exempt
def generator_blog(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            yt_link = data['link']
            return JsonResponse({'content': yt_link})
        except (KeyError, json.JSONDecodeError):
            return JsonResponse({'error', 'Données envoyées invalides'}, status=400)

        # Récuperer le lien yt
        title = yt_title(yt_link)
        # Récuperer la transcription

        # Utiliser OpenAI pour générer le blog

        # Enregistrer le blog dans une base de données

        # Retenir l'article comme réponse 

    else:
        return JsonResponse({'error', 'Request méthode invalide'}, status=405)
    return render(request, 'generator_blog.html')

def yt_title(link):
    yt = YouTube(link)
    title = yt.title
    return title


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            error_message = "Nom d'utilisateur ou mot de passe invalide"
            context = {
                'error_message' : error_message,
            }
            return render(request, 'login.html', context)
    return render(request, 'login.html')

def user_signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        repeatPassword = request.POST['repeatPassword']

        if password == repeatPassword:
            try:
                user = User.objects.create_user(username, email, password)
                user.save()
                login(request, user)
                return redirect('/')

            except:
                error_message = 'Erreur de création de compte'
                context = {
                    'error_message': error_message,
                }
                return render(request, 'signup.html', context)
        else:
            error_message = 'Le mot de passe est incorret'
            context = {
                'error_message': error_message,
            }
            return render(request, 'signup.html', context)
    return render(request, 'signup.html')

def user_logout(request):
    logout(request)
    return redirect('/')

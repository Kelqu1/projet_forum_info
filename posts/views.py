from django.shortcuts import render,get_object_or_404,redirect
from posts.models import Utilisateur
from django.contrib.auth.hashers import make_password, check_password
from posts.models import Utilisateur

# Create your views here.
def index(request):
    return render(request, 'posts/index.html')

def contact(request):
    return render(request, 'posts/contact.html')

def creation(request):
    return render(request, 'posts/creation.html')

def decoration(request):
    return render(request, 'posts/decoration.html')

def pseudo_vers_uuid(pseudo):
    #renvoie none si 
    return Utilisateur.objects.filter(pseudo=pseudo).values_list('id', flat=True).first()

def user_login(request):
    if request.method == 'POST':
        pseudo = request.POST.get('pseudo')
        user_id=pseudo_vers_uuid(pseudo)
        mdp = request.POST.get('mdp')
        if user_id:
            utilisateur = Utilisateur.objects.get(id=user_id)
            if check_password(mdp,utilisateur.mdp):
                request.session.cycle_key()
                request.session['user_id'] = str(utilisateur.id)
                return redirect('index')
        return render(request, 'posts/login.html', {'erreur': 'Pseudo ou mot de passe incorrect'})
    return render(request, 'posts/login.html')

def modification(request):
    return render(request, 'posts/modification.html')

def profil(request, user_id):
    utilisateur = get_object_or_404(Utilisateur, id=user_id)
    est_proprio = request.session.get('user_id') == str(utilisateur.id)
    infos = [
    ("Nom", utilisateur.nom),
    ("Membre depuis", utilisateur.date_creation.strftime("%d/%m/%Y")),
    ("Posts", utilisateur.posts.count()),
    ("Commentaires", utilisateur.commentaires.count()),]
        
    return render(request, 'posts/profil.html', {
        'utilisateur': utilisateur,
        'infos': infos,
        'est_proprio': est_proprio,
    })

def rgpd(request):
    return render(request, 'posts/rgpd.html')

def mentions_legales(request):
    return render(request, 'posts/mentions_legales.html')
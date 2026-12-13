from django.shortcuts import render,get_object_or_404,redirect
from posts.models import Utilisateur,Post,Topic,Commentaire
from django.contrib.auth.hashers import make_password, check_password
from django.db.models import Count,Prefetch

# Create your views here.
def index(request):
    derniers = (Post.objects
                .select_related('utilisateur')
                .annotate(nb_reponses=Count('commentaires'))
                .order_by('-date_creation'))
    topics = Topic.objects.prefetch_related(
        Prefetch('posts', queryset=derniers[:2], to_attr='derniers_posts')
    )
    return render(request, 'posts/index.html', {'topics': topics})

def contact(request):
    return render(request, 'posts/contact.html')

def creation(request):
    return render(request, 'posts/creation.html')

def decoration(request, user_id):
    return render(request, 'posts/decoration.html', {'user_id': user_id})

def pseudo_vers_uuid(pseudo):
    #renvoie none si 
    return Utilisateur.objects.filter(pseudo=pseudo).values_list('id', flat=True).first()

def post_create(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    utilisateur = get_object_or_404(Utilisateur, id=user_id)
    topics = Topic.objects.all()

    if request.method == 'POST':
        titre = request.POST.get('titre', '').strip()
        texte = request.POST.get('texte', '').strip()
        topic_id = request.POST.get('topic', '')
        erreur = None

        if not titre or not texte or not topic_id:
            erreur = "Tous les champs sont obligatoires."
        elif len(titre) > 200:
            erreur = "Le titre ne peut pas dépasser 200 caractères."

        if not erreur:
            topic = get_object_or_404(Topic, id=topic_id)

            post = Post.objects.create(
                titre=titre,
                texte=texte,
                topic=topic,
                utilisateur=utilisateur
            )

            return redirect('post_display', post_id=post.id)

        return render(request, 'posts/post_creation.html', {
            'topics': topics,
            'erreur': erreur,
            'titre': titre,
            'texte': texte,
            'topic_id': topic_id
        })

    return render(request, 'posts/post_creation.html', {
        'topics': topics
    })

def post_display(request,post_id):
    post = get_object_or_404(
        Post.objects.select_related('utilisateur', 'topic'), id=post_id
    )
    commentaires = post.commentaires.select_related('utilisateur').order_by('date_creation')
    erreur = None

    if request.method == 'POST':
        uid = request.session.get('user_id')
        utilisateur = Utilisateur.objects.filter(id=uid).first()

        texte = request.POST.get('texte', '').strip()
        if not texte:
            erreur = "Le commentaire ne peut pas être vide"
        elif len(texte) > 2000:
            erreur = "Commentaire trop long (2000 caractères maximum)"
        else:
            Commentaire.objects.create(utilisateur=utilisateur, post=post, texte=texte)
            return redirect(request.path)   # évite le renvoi du formulaire au rechargement

    return render(request, 'posts/post_display.html', {
        'post': post,
        'commentaires': commentaires,
        'erreur': erreur,
    })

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

def user_logout(request):
    request.session.flush()
    return redirect('index')

def modification(request):
    uid = request.session.get('user_id')
    utilisateur = Utilisateur.objects.filter(id=uid).first() if uid else None
    if not utilisateur:
        return redirect('login')

    erreur = None
    pseudo = utilisateur.pseudo
    if request.method == 'POST':
        if 'supprimer' in request.POST:
            utilisateur.delete()
            request.session.flush()
            return redirect('index')

        pseudo = request.POST.get('pseudo', '').strip()
        mdp = request.POST.get('mdp', '')

        if not pseudo:
            erreur = "un pseudo ne peux pas être vide"
        elif len(pseudo) > 50:
            erreur = "Le pseudo ne peut pas dépasser 50 caractères"
        elif Utilisateur.objects.filter(pseudo=pseudo).exclude(id=utilisateur.id).exists():
            erreur = "Ce pseudo est déjà pris"

        if not erreur:
            utilisateur.pseudo = pseudo
            if mdp:
                utilisateur.mdp = make_password(mdp)
            utilisateur.save()
            return redirect('profil', user_id=utilisateur.id)

    return render(request, 'posts/modification.html', {
        'erreur': erreur,
        'pseudo': pseudo,
        'utilisateur': utilisateur,
    })

def profil(request, pseudo):
    utilisateur = get_object_or_404(Utilisateur, pseudo=pseudo)
    est_proprio = request.session.get('user_id') == str(utilisateur.id)
    infos = [
    ("Peusdo", utilisateur.pseudo),
    ("Membre depuis", utilisateur.date_creation.strftime("%d/%m/%Y")),
    ("Posts", utilisateur.posts.count()),
    ("Commentaires", utilisateur.commentaires.count()),]
        
    return render(request, 'posts/profil.html', {
        'utilisateur': utilisateur,
        'infos': infos,
        'est_proprio': est_proprio,
    })

def inscription(request):
    if request.method == "POST":
        pseudo = request.POST.get("pseudo", "").strip()
        email = request.POST.get("email", "").strip().lower()
        email_confirm = request.POST.get("email_confirm", "").strip().lower()
        mdp = request.POST.get("mdp", "")
        mdp_confirm = request.POST.get("mdp_confirm", "")
        cgu = request.POST.get("cgu")

        errors = []

        if not (3 <= len(pseudo) <= 15):
            errors.append("Le pseudo doit contenir entre 3 et 15 caractères.")

        if pseudo_vers_uuid(pseudo) is not None:
            errors.append("Ce pseudo est déjà pris.")

        if not email or email != email_confirm:
            errors.append("Les adresses e-mail ne correspondent pas.")

        if Utilisateur.objects.filter(email=email).exists():
            errors.append("Cette adresse e-mail est déjà utilisée.")

        if len(mdp) < 8 :
            errors.append(
                "Le mot de passe doit contenir au moins 8 caractères, 1 minuscule, 1 majuscule, 1 chiffre et 1 caractère spécial."
            )

        if mdp != mdp_confirm:
            errors.append("Les mots de passe ne correspondent pas.")

        if not cgu:
            errors.append("Vous devez accepter les conditions générales d'utilisation.")

        if errors:
            return render(request, "posts/creation.html", {
                "errors": errors,
                "pseudo": pseudo,
                "email": email,
            })

        utilisateur = Utilisateur.objects.create(
            pseudo=pseudo,
            email=email,
            mdp=make_password(mdp),
        )
        request.session.cycle_key()
        request.session["user_id"] = str(utilisateur.id)
        return redirect("index")

    return render(request, "posts/creation.html")

def rgpd(request):
    return render(request, 'posts/rgpd.html')

def mentions_legales(request):
    return render(request, 'posts/mentions_legales.html')

def plan_du_site(request):
    return render(request, 'posts/plan_du_site.html')

def actualite(request):
    return render(request, 'posts/actualite.html')

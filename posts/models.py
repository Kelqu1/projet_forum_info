from django.db import models
import uuid

# Create your models here.
class Utilisateur(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    pseudo = models.CharField(max_length=50, unique=True)
    email = models.EmailField(max_length=128)
    mdp = models.CharField(max_length=128)  # stocker un hash, jamais en clair
    IsAdmin = models.IntegerField(default=0) #If Admin: 2; if moderator: 1 else 0
    pdp = models.CharField(max_length=255,default="images/profil.png")
    couleur_profil = models.CharField(max_length=20, default="#1a73e8")
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.pseudo


class Topic(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nom_topic = models.CharField(max_length=100)

    def __str__(self):
        return self.nom_topic


class Post(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="posts")
    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, related_name="posts")
    titre = models.CharField(max_length=200)
    texte = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre


class Commentaire(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, related_name="commentaires")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="commentaires")
    texte = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.utilisateur} sur {self.post}"

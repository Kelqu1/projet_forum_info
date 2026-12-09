from django.contrib import admin
from . models import Commentaire,Post,Utilisateur,Topic
# Register your models here.

admin.site.register(Commentaire)
admin.site.register(Post)
admin.site.register(Utilisateur)
admin.site.register(Topic)
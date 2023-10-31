from django.contrib import admin
from recherches.models import (Vote, PhotoSolution, Categorie, Branche, Utilisateur, Solution, Chapitre, Classe, Exo, 
                               Livre, Matiere, Statut, Niveau)

admin.site.register(Niveau)
admin.site.register(Statut)
admin.site.register(Livre)
admin.site.register(Chapitre)
admin.site.register(Exo)
admin.site.register(Classe)
admin.site.register(Matiere)
admin.site.register(Solution)
admin.site.register(Utilisateur)
admin.site.register(Branche)
admin.site.register(Categorie)
admin.site.register(PhotoSolution)
admin.site.register(Vote)
from django.contrib import admin
from recherches.models import (Notation, Photo, Categorie, Branche, Utilisateur, Propos_Correction, Chapitre, Classe, Exo, 
                               Livre, Matiere, Statut, Niveau)

admin.site.register(Niveau)
admin.site.register(Statut)
admin.site.register(Livre)
admin.site.register(Chapitre)
admin.site.register(Exo)
admin.site.register(Classe)
admin.site.register(Matiere)
admin.site.register(Propos_Correction)
admin.site.register(Utilisateur)
admin.site.register(Branche)
admin.site.register(Categorie)
admin.site.register(Photo)
admin.site.register(Notation)
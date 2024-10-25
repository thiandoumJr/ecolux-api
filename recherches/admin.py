from django.contrib import admin
from recherches.models import (Vote, PhotoSolution, PhotoDocument, Categorie, Utilisateur, Solution, Dossier, 
                               Livre, Partie, Matiere, Statut, Niveau, ProfilEleve, Reputation, Pays, StoresLink, 
                               PropositionLivre, Celebrity)

admin.site.register(Niveau)
admin.site.register(Statut)
admin.site.register(PropositionLivre)
admin.site.register(Livre)
admin.site.register(Partie)
admin.site.register(Matiere)
admin.site.register(Solution)
admin.site.register(Dossier)
admin.site.register(Utilisateur)
admin.site.register(Categorie)
admin.site.register(PhotoSolution)
admin.site.register(PhotoDocument)
admin.site.register(Vote)
admin.site.register(ProfilEleve)
admin.site.register(Reputation)
admin.site.register(Pays)
admin.site.register(StoresLink)
admin.site.register(Celebrity)
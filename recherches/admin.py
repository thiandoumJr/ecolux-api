from django.contrib import admin
from recherches.models import Ecole, Photo, Categorie, Branche, Eleve, Propos_Correction, Auteur, Chapitre, Classe, Exo, Livre, MaisonEdition, Matiere, Question, SousQuestion, TypeSquelette

admin.site.register(Livre)
admin.site.register(Chapitre)
admin.site.register(Exo)
admin.site.register(Question)
admin.site.register(SousQuestion)
admin.site.register(Auteur)
admin.site.register(Classe)
admin.site.register(MaisonEdition)
admin.site.register(Matiere)
admin.site.register(TypeSquelette)
admin.site.register(Ecole)
admin.site.register(Propos_Correction)
admin.site.register(Eleve)
admin.site.register(Branche)
admin.site.register(Categorie)
admin.site.register(Photo)
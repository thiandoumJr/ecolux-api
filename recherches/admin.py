from django.contrib import admin
from recherches.models import Notation, Photo, Categorie, Branche, Eleve, Propos_Correction, Chapitre, Classe, Exo, Livre,  Matiere

admin.site.register(Livre)
admin.site.register(Chapitre)
admin.site.register(Exo)
admin.site.register(Classe)
admin.site.register(Matiere)
admin.site.register(Propos_Correction)
admin.site.register(Eleve)
admin.site.register(Branche)
admin.site.register(Categorie)
admin.site.register(Photo)
admin.site.register(Notation)
from django.contrib import admin
from .models import ProfilProfesseur, Etablissement, Cours

# Register your models here.

admin.site.register(ProfilProfesseur)
admin.site.register(Cours)
# admin.site.register(Matiere)
# admin.site.register(Categorie)
admin.site.register(Etablissement)
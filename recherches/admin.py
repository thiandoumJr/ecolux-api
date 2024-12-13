from django.contrib import admin
from django import forms
from recherches.models import (Vote, PhotoSolution, PhotoDocument, Categorie, Utilisateur, Solution, Dossier, 
                               Livre, Partie, Matiere, Statut, Niveau, ProfilEleve, Reputation, Pays, StoresLink, 
                               PropositionLivre, Celebrity, EcoluxCompany, TypeEpreuve, PropositionTypeEpreuve,
                               PropositionEpreuve, PropositionDocument, Epreuve, Document, Ecole, PropositionEcole, 
                               Localite, ProfilProfesseur)



class ProfilProfesseurForm(forms.ModelForm):
    class Meta:
        model = ProfilProfesseur
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # If editing an existing instance, limit choices to current matieres_enseignees
        if self.instance.pk:
            self.fields['niveaux_enseignes_validated'].queryset = self.instance.niveaux_enseignes.all()
            self.fields['matieres_enseignees_validated'].queryset = self.instance.matieres_enseignees.all()



class ProfilProfesseurAdmin(admin.ModelAdmin):
    form = ProfilProfesseurForm
    filter_horizontal = ('niveaux_enseignes', 'niveaux_enseignes_validated', 'matieres_enseignees', 'matieres_enseignees_validated')
    
    # Optional: Custom display methods
    list_display = ('nom', 'get_niveaux_enseignes', 'get_niveaux_enseignes_validated', 'get_matieres_enseignees', 'get_matieres_validated')
    

    def get_niveaux_enseignes(self, obj):
        return ", ".join([n.nom for n in obj.niveaux_enseignes.all()])
    get_niveaux_enseignes.short_description = 'Niveaux Enseignées'
    
    def get_niveaux_enseignes_validated(self, obj):
        return ", ".join([n.nom for n in obj.niveaux_enseignes_validated.all()])
    get_niveaux_enseignes_validated.short_description = 'Niveaux Validées'

    def get_matieres_enseignees(self, obj):
        return ", ".join([m.nom for m in obj.matieres_enseignees.all()])
    get_matieres_enseignees.short_description = 'Matières Enseignées'
    
    def get_matieres_validated(self, obj):
        return ", ".join([m.nom for m in obj.matieres_enseignees_validated.all()])
    get_matieres_validated.short_description = 'Matières Validées'


class PropositionTypeEpreuveAdmin(admin.ModelAdmin):
    search_fields = ('nom', 'id', 'pays__nom')

class TypeEpreuveAdmin(admin.ModelAdmin):
    search_fields = ('nom', 'id', 'pays__nom')

class PropositionEcoleAdmin(admin.ModelAdmin):
    search_fields = ('nom', 'id', 'localite__nom', 'pays__nom')

class EcoleAdmin(admin.ModelAdmin):
    search_fields = ('nom', 'id', 'localite__nom', 'pays__nom')

class LocaliteAdmin(admin.ModelAdmin):
    search_fields = ('nom', 'id')

class UtilisateurAdmin(admin.ModelAdmin):
    search_fields = ('email', 'id', 'identifiant')


class PropositionDocumentInline(admin.TabularInline):
    model = PropositionDocument
    extra = 1  # Allows adding one extra empty book form
    #fields = ['id']  # Only show specific fields in the inline
    #readonly_fields = ['some_field']  # Make some fields read-only

class PropositionEpreuveAdmin(admin.ModelAdmin):
    inlines = [PropositionDocumentInline]


class DocumentInline(admin.TabularInline):
    model = Document
    extra = 1  # Allows adding one extra empty book form
    #fields = ['id']  # Only show specific fields in the inline
    #readonly_fields = ['some_field']  # Make some fields read-only

class EpreuveAdmin(admin.ModelAdmin):
    inlines = [DocumentInline]


admin.site.register(Niveau)
admin.site.register(Statut)
admin.site.register(PropositionLivre)
admin.site.register(Livre)
admin.site.register(Partie)
admin.site.register(Matiere)
admin.site.register(Solution)
admin.site.register(Utilisateur, UtilisateurAdmin)
admin.site.register(Categorie)
admin.site.register(PhotoSolution)
admin.site.register(Vote)
admin.site.register(ProfilEleve)
admin.site.register(Reputation)
admin.site.register(ProfilProfesseur, ProfilProfesseurAdmin)
admin.site.register(Pays)
admin.site.register(Localite, LocaliteAdmin)
admin.site.register(StoresLink)
admin.site.register(Celebrity)
admin.site.register(EcoluxCompany)
admin.site.register(PropositionTypeEpreuve, PropositionTypeEpreuveAdmin)
admin.site.register(TypeEpreuve, TypeEpreuveAdmin)
admin.site.register(PropositionDocument)
admin.site.register(PropositionEpreuve, PropositionEpreuveAdmin)
admin.site.register(Document)
admin.site.register(Epreuve, EpreuveAdmin)
admin.site.register(Dossier)
admin.site.register(PhotoDocument)
admin.site.register(PropositionEcole, PropositionEcoleAdmin)
admin.site.register(Ecole, EcoleAdmin)

from django.contrib import admin
from django import forms
from recherches.models import (Vote, PhotoSolution, PhotoDocument, Categorie, Utilisateur, Solution, VARSolution, AutomatedShortList, Dossier, 
                               Livre, Partie, Matiere, Statut, Niveau, ProfilEleve, Reputation, Pays, StoresLink, 
                               PropositionLivre, Celebrity, EcoluxCompany, TypeEpreuve, PropositionTypeEpreuve,
                               PropositionEpreuve, Epreuve, Document, Ecole, PropositionEcole, 
                               Localite, ProfilProfesseur, GlobalData,
                               actforall_enregistrement_new_action, actforall_archive_actions, ActForAll, z1_classement_apport_de_cahiers
                               , z1_classement_apport_de_docs, z1_classement_invitation_eleves, z1_classement_invitation_professeurs
                               , z1_classement_mise_en_contact_precieuse, z1_classement_partage_de_solution
                               , z1_classement_production_de_videos_scientifiques
                               , z2_backup_classement_apport_de_cahiers, z2_backup_classement_apport_de_docs
                               , z2_backup_classement_invitation_eleves, z2_backup_classement_invitation_professeurs
                               , z2_backup_classement_mise_en_contact_precieuse, z2_backup_classement_partage_de_solution 
                               , z2_backup_classement_production_de_videos_scientifiques
                               )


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



class DocumentInline(admin.TabularInline):
    model = Document
    extra = 1  # Allows adding one extra empty book form
    #fields = ['id']  # Only show specific fields in the inline
    #readonly_fields = ['some_field']  # Make some fields read-only


class PropositionEpreuveAdmin(admin.ModelAdmin):
    inlines = [DocumentInline]
    list_display = ('id', 'get_type_epreuve' , 'annee_scolaire'
                    , 'get_new_proposition_type_epreuve' , 'get_new_proposition_ecole', 'get_etat'
                    , 'nbre_parties' , 'is_corrected'
                    , 'get_ecole', 'get_user', 'get_pays', 'get_niveaux', 'get_matieres')
    
    def get_type_epreuve(self, obj):
        val = ""
        if (obj.type_epreuve):
            val = val + obj.type_epreuve.nom 
        return val
    
    def get_new_proposition_type_epreuve(self, obj):
        val = ""
        if (obj.new_type_epreuve_proposition):
            val = val + str(obj.new_type_epreuve_proposition)
        return val
    
    def get_new_proposition_ecole(self, obj):
        val = ""
        if (obj.new_ecole_proposition):
            val = val + str(obj.new_ecole_proposition)
        return val
    
    def get_etat(self, obj):
        val = ""
        if obj.etat == PropositionEpreuve.Etat.A_TRAITER:
            val = val + "A_TRAITER"

        elif obj.etat == PropositionEpreuve.Etat.ACCEPTE:
            val = val + "ACCEPTE"

        elif obj.etat == PropositionEpreuve.Etat.REJETE:
            val = val + "REJETE"

        elif obj.etat == PropositionEpreuve.Etat.SUCCES_EXECUTION:
            val = val + "SUCCESS_EXECUTION"
        return val
    
    def is_corrected(self, obj):
        val = ""
        if (obj.est_corrige):
            val = "Corrigée"
        else:
            val = "Non corrigée"
        return val
    
    def get_ecole(self, obj):
        val = ""
        if (obj.ecole):
            val = val + obj.ecole.nom 
        return val
    
    def get_user(self, obj):
        val = ""
        if (obj.utilisateur):
            val = val + "user" + str(obj.utilisateur.id) + " - " + obj.utilisateur.first_name  + " " + obj.utilisateur.last_name
        return val
    
    
    def get_pays(self, obj):
        return ", ".join([p.nom for p in obj.pays.all()])
    
    def get_niveaux(self, obj):
        return ", ".join([n.nom for n in obj.niveaux.all()])
    
    def get_matieres(self, obj):
        return ", ".join([m.nom for m in obj.matieres.all()])


class EpreuveAdmin(admin.ModelAdmin):
    inlines = [DocumentInline]
    list_display = ('id', 'get_type_epreuve', 'annee_scolaire', 'is_actif', 'nbre_parties' , 'is_corrected'
                    , 'get_ecole', 'get_user', 'get_pays', 'get_niveaux', 'get_matieres')
    
    def get_type_epreuve(self, obj):
        val = ""
        if (obj.type_epreuve):
            val = val + obj.type_epreuve.nom 
        return val
    
    def is_actif(self, obj):
        val = ""
        if (obj.actif):
            val = "Active"
        else:
            val = "Inactive"
        return val
    
    def is_corrected(self, obj):
        val = ""
        if (obj.est_corrige):
            val = "Corrigée"
        else:
            val = "Non corrigée"
        return val
    
    def get_ecole(self, obj):
        val = ""
        if (obj.ecole):
            val = val + obj.ecole.nom 
        return val
    
    def get_user(self, obj):
        val = ""
        if (obj.utilisateur):
            val = val + "user" + str(obj.utilisateur.id) + " - " + obj.utilisateur.first_name  + " " + obj.utilisateur.last_name
        elif (obj.proposition_origine and obj.proposition_origine.utilisateur):
            val = val + "user" + str(obj.proposition_origine.utilisateur.id) + " - " + obj.proposition_origine.utilisateur.first_name  + " " + obj.proposition_origine.utilisateur.last_name
        return val
    
    def get_pays(self, obj):
        return ", ".join([p.nom for p in obj.pays.all()])
    
    def get_niveaux(self, obj):
        return ", ".join([n.nom for n in obj.niveaux.all()])
    
    def get_matieres(self, obj):
        return ", ".join([m.nom for m in obj.matieres.all()])
    



class SolutionAdmin(admin.ModelAdmin): 
    list_display = ('id', 'is_active' , 'is_champion', 'get_user', 'nb_signalements', 'nb_vues', 'nb_telechargements'
                  , 'score', 'get_pays', 'get_partie', 'get_ressource')
    
    def is_active(self, obj):
        val = ""
        if (obj.active):
            val = "Active"
        else:
            val = "Inactive"
        return val
    
    def is_champion(self, obj):
        val = ""
        if (obj.champion):
            val = "Championne"
        else:
            val = "Non championne"
        return val
    
    def get_user(self, obj):
        val = ""
        if (obj.utilisateur):
            val = val + "user" + str(obj.utilisateur.id) + " - " + obj.utilisateur.first_name  + " " + obj.utilisateur.last_name
        return val
    
    def get_pays(self, obj):
        val = ""
        if (obj.pays):
            val = obj.pays.nom
        return val
    
    def get_partie(self, obj):
        steps = []
        if (obj.partie):
            if (obj.partie.titre or obj.partie.nom):
                steps = [(obj.partie.titre and obj.partie.titre.strip()) or (obj.partie.nom and obj.partie.nom.strip())] + steps
            partie = obj.partie.partie_parente
    
        while (partie):
            if (partie.titre or partie.nom):
                steps = [(partie.titre and partie.titre.strip()) or (partie.nom and partie.nom.strip())] + steps
            partie = partie.partie_parente
    
        return " » ".join([str(s) for s in steps])
    
    def get_ressource(self, obj):
        val = ""
        if obj.partie:
            if obj.partie.epreuve:
                if obj.partie.epreuve.type_epreuve:
                    val = val + obj.partie.epreuve.type_epreuve.nom
                
                if (obj.partie.epreuve.numero > -1):
                    val = val + " " + str(obj.partie.epreuve.numero)

                matieres = ", ".join([m.nom for m in obj.partie.epreuve.matieres.all()])
                niveaux = ", ".join([n.nom for n in obj.partie.epreuve.niveaux.all()])

                val = val + " / " + matieres + " / " + niveaux 
        
            elif obj.partie.livre:
                val = val + obj.partie.livre.nom

                matieres = ", ".join([m.nom for m in obj.partie.livre.matieres.all()])
                niveaux = ", ".join([n.nom for n in obj.partie.livre.niveaux.all()])

                val = val + " / " + matieres + " / " + niveaux 

        return val
        

    
class PropositionLivreAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom', 'get_etat' , 'nbre_chapitres', 'nbre_pages', 'is_corrected', 'get_user', 'get_pays'
                    , 'get_niveaux', 'get_matieres')


    def get_etat(self, obj):
        val = ""
        if obj.etat == PropositionLivre.Etat.A_TRAITER:
            val = val + "A_TRAITER"

        elif obj.etat == PropositionLivre.Etat.ACCEPTE:
            val = val + "ACCEPTE"

        elif obj.etat == PropositionLivre.Etat.REJETE:
            val = val + "REJETE"

        elif obj.etat == PropositionLivre.Etat.SUCCES_EXECUTION:
            val = val + "SUCCESS_EXECUTION"
        return val
    
    def is_corrected(self, obj):
        val = ""
        if (obj.est_corrige):
            val = "Corrigé"
        else:
            val = "Non corrigé"
        return val
    
    def get_user(self, obj):
        val = ""
        if (obj.utilisateur):
            val = val + "user" + str(obj.utilisateur.id) + " - " + obj.utilisateur.first_name  + " " + obj.utilisateur.last_name
        return val
    
    def get_pays(self, obj):
        return ", ".join([p.nom for p in obj.pays.all()])
    
    def get_niveaux(self, obj):
        return ", ".join([n.nom for n in obj.niveaux.all()])
    
    def get_matieres(self, obj):
        return ", ".join([m.nom for m in obj.matieres.all()])


class LivreAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom', 'is_actif' , 'nbre_chapitres', 'nbre_pages', 'is_corrected', 'get_user', 'get_pays'
                    , 'get_niveaux', 'get_matieres')
    

    def is_actif(self, obj):
        val = ""
        if (obj.actif):
            val = "Actif"
        else:
            val = "Inactif"
        return val
    
    def is_corrected(self, obj):
        val = ""
        if (obj.est_corrige):
            val = "Corrigé"
        else:
            val = "Non corrigé"
        return val
    
    def get_user(self, obj):
        val = ""
        if (obj.utilisateur):
            val = val + "user" + str(obj.utilisateur.id) + " - " + obj.utilisateur.first_name  + " " + obj.utilisateur.last_name
        return val
    
    def get_pays(self, obj):
        return ", ".join([p.nom for p in obj.pays.all()])
    
    def get_niveaux(self, obj):
        return ", ".join([n.nom for n in obj.niveaux.all()])
    
    def get_matieres(self, obj):
        return ", ".join([m.nom for m in obj.matieres.all()])


admin.site.register(Niveau)
admin.site.register(Statut)
admin.site.register(PropositionLivre, PropositionLivreAdmin)
admin.site.register(Livre, LivreAdmin)
admin.site.register(Partie)
admin.site.register(Matiere)
admin.site.register(Solution, SolutionAdmin)
admin.site.register(VARSolution)
admin.site.register(AutomatedShortList)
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
admin.site.register(GlobalData)
admin.site.register(PropositionTypeEpreuve, PropositionTypeEpreuveAdmin)
admin.site.register(TypeEpreuve, TypeEpreuveAdmin)
admin.site.register(PropositionEpreuve, PropositionEpreuveAdmin)
admin.site.register(Document)
admin.site.register(Epreuve, EpreuveAdmin)
admin.site.register(Dossier)
admin.site.register(PhotoDocument)
admin.site.register(PropositionEcole, PropositionEcoleAdmin)
admin.site.register(Ecole, EcoleAdmin)

admin.site.register(actforall_enregistrement_new_action)
admin.site.register(actforall_archive_actions)
admin.site.register(ActForAll)
admin.site.register(z1_classement_apport_de_cahiers)
admin.site.register(z1_classement_apport_de_docs)
admin.site.register(z1_classement_invitation_eleves)
admin.site.register(z1_classement_invitation_professeurs)
admin.site.register(z1_classement_mise_en_contact_precieuse)
admin.site.register(z1_classement_partage_de_solution)
admin.site.register(z1_classement_production_de_videos_scientifiques)
admin.site.register(z2_backup_classement_apport_de_cahiers)
admin.site.register(z2_backup_classement_apport_de_docs)
admin.site.register(z2_backup_classement_invitation_eleves)
admin.site.register(z2_backup_classement_invitation_professeurs)
admin.site.register(z2_backup_classement_mise_en_contact_precieuse)
admin.site.register(z2_backup_classement_partage_de_solution)
admin.site.register(z2_backup_classement_production_de_videos_scientifiques)

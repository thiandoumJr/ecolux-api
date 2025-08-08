from django.db import models
from django.core.exceptions import ValidationError
from datetime import datetime
from django.contrib.postgres.fields import ArrayField
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import pre_delete
from django.dispatch import receiver
from .custom_classes import CustomUserManager
from django.core.files.storage import default_storage
#from salleDesProfs.models import (ProfilProfesseur)




class ShoppingZone(models.Model) :
  nom = models.CharField(max_length=250, null=False, blank=False, unique=True)
  active = models.BooleanField(default=False)

  def __str__ (self) :
    return self.nom + '_' + str(self.active) 
    

class Localite(models.Model) :
  nom = models.CharField(max_length=250, null=False, blank=False)    
  localite_parente = models.ForeignKey('self', on_delete = models.SET_NULL, blank=True, null=True, related_name='sous_localites')
  shopping_zone = models.ForeignKey(ShoppingZone, on_delete = models.SET_NULL, blank=True, null=True, related_name = 'localites')
    
  def __str__(self) : 
    val = str(self.id)
    localite = self
    while(localite):
      val = val + localite.nom + "_"
      localite = localite.localite_parente
    return val


class Pays(models.Model):
  indicatif = models.CharField(blank=False, unique=True, max_length=5)
  nom = models.CharField(blank=False, unique=True, max_length=250)
  code = models.CharField(blank=False, unique=True, max_length=7)
  tel = models.IntegerField(blank=False)
  drapeau = models.ImageField(upload_to='images/flags', blank=True)
  localite = models.OneToOneField(Localite, on_delete = models.SET_NULL, blank=True, null=True, related_name='pays')  
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  class Meta:
    ordering = ['nom']
    #verbose_name = _("Niveau")
    #verbose_name_plural = _("Niveaux")

  def __str__(self):
    return self.nom
  
class GroupeEquivalent(models.Model):
   nom = models.CharField(max_length=50, unique=True)

   def __str__(self):
    return self.nom
   

class Niveau(models.Model):
  rang = models.IntegerField(blank=False)
  nom = models.CharField(blank=False, max_length=250)
  niveau_parent = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True, related_name='sous_niveaux')
  groupe_equivalent = models.ForeignKey(GroupeEquivalent, on_delete=models.SET_NULL, blank=True, null=True, related_name='niveaux_group')
  description = models.TextField(blank=True)
  pays = models.ManyToManyField(Pays, blank=True, related_name='niveaux_pays')
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  class Meta:
    ordering = ['rang']
    verbose_name = _("Niveau")
    verbose_name_plural = _("Niveaux")

  def __str__(self):
    return self.nom + '_rang' + str(self.rang)



class Statut(models.Model):
  class Rank(models.IntegerChoices):
        ELEVE = 1
        ETUDIANT = 2
        PROFESSEUR = 3
  rang = models.IntegerField(blank=False, choices=Rank.choices)
  nom = models.CharField(blank=False, max_length=50)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  class Meta:
    ordering = ['rang']

  def __str__(self):
    return self.nom
  
class Categorie(models.Model):
  rang = models.IntegerField(blank=False, null=True)
  nom = models.CharField(max_length=100, blank=False)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['rang']

  def __str__(self):
    return self.nom


class Matiere(models.Model):
  rang = models.IntegerField(blank=False, null=True)
  photo = models.ImageField(upload_to='images/matieres', blank=True)
  nom = models.CharField(max_length=250, blank=False)
  aliases = models.CharField(max_length=250, blank=True)
  description = models.TextField(blank=True)
  categorie = models.ForeignKey(
      Categorie, on_delete=models.CASCADE, blank=False, null=True)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['rang']

  def __str__(self):
    return self.nom + '_' + self.niveaux.all()[0].nom
   


class PropositionEcole(models.Model):
  class Etat(models.IntegerChoices):
        A_TRAITER = 0, "A_TRAITER"
        ACCEPTE = 1, "ACCEPTEE"
        REJETE = -1, "REJETEE"

  photo = models.ImageField(upload_to='images/ecoles', blank=True, null=True)
  nom = models.CharField(max_length=250, blank=False, null=True)
  aliases = models.CharField(max_length=250, blank=True, null=True)
  etat = models.IntegerField(blank=True, default=Etat.A_TRAITER, choices=Etat.choices)
  localite = models.ForeignKey(Localite, on_delete = models.SET_NULL, blank=True, null=True, related_name='propositions_ecoles_localite')  
  description = models.TextField(blank=True, null=True)
  pays = models.ForeignKey(Pays, on_delete=models.SET_NULL, blank=False, null=True, related_name='propositions_ecoles_pays')
  adresse = models.CharField(max_length=250, blank=True, null=True)
  localisation = models.URLField(max_length=50, blank=True, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)


  class Meta:
      verbose_name = _("Proposition Ecole")
      verbose_name_plural = _("Propositions Ecoles")

  def __str__(self):
    return self.nom
  

class Ecole(models.Model):
  photo = models.ImageField(upload_to='images/ecoles', blank=True)
  nom = models.CharField(max_length=250, blank=False, null=True)
  aliases = models.CharField(max_length=250, blank=True, null=True)
  localite = models.ForeignKey(Localite, on_delete = models.SET_NULL, blank=True, null=True, related_name='ecoles_localite')  
  description = models.TextField(blank=True, null=True)
  pays = models.ForeignKey(Pays, on_delete=models.SET_NULL, blank=False, null=True, related_name='ecoles_pays')
  adresse = models.CharField(max_length=250, blank=True, null=True)
  proposition_origine = models.OneToOneField(PropositionEcole, on_delete=models.SET_NULL, related_name='ecole', blank=True, null=True)
  localisation = models.URLField(max_length=50, blank=True, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
      verbose_name = _("Ecole")
      verbose_name_plural = _("Ecoles")

  def __str__(self):
    return self.nom



class ProfilEleve(models.Model):  
  niveau = models.ForeignKey(Niveau, on_delete=models.SET_NULL, blank=False, null=True)
  mode_discret = models.BooleanField(blank=False, default=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  reputation = models.IntegerField(blank=True, default=0)
  nb_solutions = models.IntegerField(blank=True, default=0)
  last_solution_at = models.DateTimeField(blank=True, null=True)
  moyenne_ecole_sur_20 = models.FloatField(blank=True, default=0)
  nb_premiers_votes = models.IntegerField(blank=True, default=0)
  authorizations = models.ManyToManyField(Matiere, blank=True)  
  retributions = models.TextField(blank=True, default=";;;;;;;;;")
  new_ecole_proposition = models.OneToOneField(PropositionEcole, on_delete=models.SET_NULL, related_name='eleve_proposition_ecole', blank=True, null=True)
  ecole = models.ForeignKey(Ecole, on_delete=models.SET_NULL, blank=True, null=True)
  green_card = models.BooleanField(default=False)


  def __str__(self):
      return str(self.id)# + '_' + self.eleve_utilisateur.email + '_' + self.eleve_utilisateur.first_name + '_' + self.eleve_utilisateur.last_name


class Reputation(models.Model):  
  eleve = models.ForeignKey(ProfilEleve, related_name='reputations', on_delete=models.CASCADE, blank=False)
  matiere = models.ForeignKey(Matiere, related_name='reputations', on_delete=models.CASCADE, blank=False)
  score = models.IntegerField(blank=True, default=0)  

  class Meta:
    constraints = [
      models.UniqueConstraint(fields=['eleve', 'matiere'], name='unique_matiere_reputation')
    ]


class ProfilProfesseur(models.Model):
    
    class Sexe(models.IntegerChoices):
      HOMME = 1, 'HOMME'
      FEMME = 2, 'FEMME'
    
    est_disponible = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    prenom = models.CharField(max_length=250, blank=True, null=True)
    nom = models.CharField(max_length=250, blank=True, null=True)
    date_naissance = models.DateField(blank=True, null=True)
    lieu_naissance = models.CharField(max_length=250, blank=True, null=True)
    sexe = models.IntegerField(choices=Sexe.choices, blank=True, null=True)
    nationalite = models.ForeignKey(Pays, on_delete=models.SET_NULL, blank=True, null=True, related_name='profs_nationalite')
    est_identifie = models.BooleanField(default=False)
    pays = models.ForeignKey(Pays, on_delete=models.SET_NULL, blank=True, null=True, related_name='profs_pays')
    localite = models.ForeignKey(Localite, on_delete=models.SET_NULL, blank=True, null=True, related_name='profs_localite')
    numero_telephone = models.CharField(max_length=20, blank=True, null=True)
    adresse_precise = models.CharField(max_length=250, blank=True, null=True)
    gps = models.JSONField(blank=True, null=True)
    nin = models.CharField(max_length=50, blank=True, null=True)
    num_passport = models.CharField(max_length=50, blank=True, null=True)
    photo_identifiee = models.ImageField(upload_to='images/professeurs', blank=True, null=True)
    est_enseignant_de_metier = models.BooleanField(blank=True, null=True)
    annees_d_experience = models.IntegerField(default=0)
    references = models.TextField(blank=True, null=True)
    ecoles_enseignees = models.ManyToManyField(Ecole, blank=True, related_name='profs_ecole')
    new_ecoles_proposees = models.ManyToManyField(PropositionEcole, blank=True, related_name='profs_ecole_proposition')
    niveaux_enseignes = models.ManyToManyField(Niveau, blank=True, related_name='profs_niveau')
    matieres_enseignees = models.ManyToManyField(Matiere, blank=True, related_name='profs_matiere')
    # ManyToMany field limited to niveaux_enseignes
    niveaux_enseignes_validated = models.ManyToManyField(
        Niveau, 
        related_name='profs_niveau_validated',
        blank=True
    )

    # ManyToMany field limited to matieres_enseignees
    matieres_enseignees_validated = models.ManyToManyField(
        Matiere, 
        related_name='profs_matiere_validated',
        blank=True
    )
    est_autorise_par_l_etat= models.BooleanField(default=False)
    feu_vert_ecolux = models.BooleanField(default=False)
    feu_vert_ecolux_et_besoin_complement_dossier = models.BooleanField(blank=False, default=False)
    verification_profil_terminee = models.BooleanField(default=False)
    date_verification_profil_terminee = models.DateTimeField(blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    url_formulaire = models.URLField(blank=True, null=True)
    url_complement_formulaire = models.URLField(blank=True, null=True)
    passEtudeDossierPaid = models.BooleanField(blank=False, default=False)
    passEtudeDossierPaidDate = models.DateTimeField(blank=True, null=True)
    passEtudeComplementDossierPaid = models.BooleanField(blank=False, default=False)
    passEtudeComplementDossierPaidDate = models.DateTimeField(blank=True, null=True)
    nbre_potentiels_clients = models.IntegerField(default=0)
    nbre_potentiels_clients_since_pass_paid = models.IntegerField(default=0)
    passPaid = models.BooleanField(blank=False, default=False)
    passRenew = models.DateTimeField(blank=True, null=True)
    passTo = models.DateTimeField(blank=True, null=True)
    passSince = models.DateTimeField(blank=True, null=True)
    exclusion = models.BooleanField(default=False)
    motif_exclusion = models.TextField(blank=True, null=True)


    def clean(self):
      if self.id:
        # Validate that all validated subjects are in niveaux_enseignes
        invalid_niveaux = set(self.niveaux_enseignes_validated.all()) - set(self.niveaux_enseignes.all())
        
        # Validate that all validated subjects are in matieres_enseignees
        invalid_matieres = set(self.matieres_enseignees_validated.all()) - set(self.matieres_enseignees.all())

        if invalid_niveaux:
            raise ValidationError({
                'niveaux_enseignes_validated': 
                f'Les niveaux validés ({", ".join(n.nom for n in invalid_niveaux)}) doivent être parmi les niveaux enseignés.'
            })
        
        if invalid_matieres:
            raise ValidationError({
                'matieres_enseignees_validated': 
                f'Les matières validées ({", ".join(m.nom for m in invalid_matieres)}) doivent être parmi les matières enseignées.'
            })

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)
    

    def __str__(self):
      return str(self.id)# + '_' + self.professeur_utilisateur.email + '_' + self.professeur_utilisateur.first_name + '_' + self.professeur_utilisateur.last_name
    


    
class Utilisateur(AbstractUser): 
  email = models.EmailField(max_length=50, blank=False, null=False, unique=True)
  USERNAME_FIELD = 'email'
  REQUIRED_FIELDS = ['first_name', 'last_name'] #required for admin superuser creation

  objects = CustomUserManager()

  statut = models.ForeignKey(Statut, on_delete=models.SET_NULL, blank=False, null=True)
  photo = models.ImageField(upload_to='images/utilisateurs', blank=True)
  first_name = models.CharField(max_length=200, blank=False)
  last_name = models.CharField(max_length=200, blank=False)
  pays = models.ForeignKey(Pays, on_delete=models.SET_NULL, related_name='utilisateur', null=True, blank=False)
  logins_count = models.IntegerField(blank=True, default=0)
  username = models.CharField(max_length=50, blank=True, null=True, unique=True) 
  tel = models.CharField(max_length=20, blank=True, null=True)
  indicatif = models.CharField(max_length=5, blank=True, null=True)
  password = models.CharField(max_length=250, blank=False)
  coordonnees_gps = models.JSONField(max_length=100, blank=True, null=True)
  infos_basic_updated_at = models.DateTimeField(blank=True, null=True)
  eleve = models.OneToOneField(ProfilEleve, on_delete=models.SET_NULL, blank=True, null=True)
  professeur = models.OneToOneField(ProfilProfesseur, on_delete=models.SET_NULL, blank=True, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  passPaid = models.BooleanField(blank=False, default=False)
  passRenew = models.DateTimeField(blank=True, null=True)
  passTo = models.DateTimeField(blank=True, null=True)
  passSince = models.DateTimeField(blank=True, null=True)
  expoNotifToken = models.CharField(max_length=250, blank=True, null=True)
  
  class Meta:
      verbose_name = _("Utilisateur")
      verbose_name_plural = _("Utilisateurs")

  def __str__(self):
      return str(self.id) + '_' + self.email + '_' + self.first_name + '_' + self.last_name
  




class PropositionLivre(models.Model):
  class Etat(models.IntegerChoices):
        A_TRAITER = 0, "A_TRAITER"
        ACCEPTE = 1, "ACCEPTEE"
        REJETE = -1, "REJETEE"
        SUCCES_EXECUTION = 2, "SCRIPT SUCCESS EXECUTION"
        PROBLEME_EXECUTION = -2, "SCRIPT ECHEC EXECUTION"
  couverture = models.ImageField(upload_to='images/livres', blank=True)
  nom = models.CharField(max_length=250, blank=False)
  aliases = models.CharField(max_length=250, blank=True)
  etat = models.IntegerField(blank=True, default=Etat.A_TRAITER, choices=Etat.choices)
  message = models.TextField(blank=True)
  date_publication = models.DateField(blank=True, null=True)
  edition = models.CharField(max_length=50, blank=True)
  description = models.TextField(blank=True)
  est_corrige = models.BooleanField(default=False, blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=True, null=True)
  phone_number_author = models.CharField(max_length=20, blank=True)
  matieres = models.ManyToManyField(Matiere, blank=True)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  pays = models.ManyToManyField(Pays, blank=True)
  auteurs = models.CharField(max_length=250, blank=True)
  maison_edition = models.CharField(max_length=250, blank=True)
  nbre_pages = models.IntegerField(blank=False)
  nbre_chapitres = models.IntegerField(default= -1, blank=True) 
  composition = models.JSONField(blank=True, null=True)
  

  class Meta:
      ordering = ("nom", "id")
      verbose_name = _("Proposition_Livre")
      verbose_name_plural = _("Propositions_Livres")

  def __str__(self):
      return str(self.nom) + '_Etat' + str(self.etat) + '_Id' + str(self.id) + '_NbPages' + str(self.nbre_pages) + '_Corrige' + str(self.est_corrige) + '_Pays' + str(self.pays)
   


class Livre(models.Model):
  couverture = models.ImageField(upload_to='images/livres', blank=True)
  nom = models.CharField(max_length=250, blank=False)
  aliases = models.CharField(max_length=250, blank=True)
  actif = models.BooleanField(default=False)
  proposition_origine = models.OneToOneField(PropositionLivre, on_delete=models.SET_NULL, related_name='livre', blank=True, null=True)
  date_publication = models.DateField(blank=True, null=True)
  edition = models.CharField(max_length=50, blank=True)
  description = models.TextField(blank=True)
  est_corrige = models.BooleanField(default=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=True, null=True)
  matieres = models.ManyToManyField(Matiere, blank=True)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  pays = models.ManyToManyField(Pays, blank=True)
  auteurs = models.CharField(max_length=250, blank=True)
  maison_edition = models.CharField(max_length=250, blank=True)
  nbre_pages = models.IntegerField(blank=False, default=-1)
  nbre_chapitres = models.IntegerField(default= -1)
  composition = models.JSONField(blank=True, null=True)


  class Meta:
      ordering = ("nom", "id")
      verbose_name = _("Livre")
      verbose_name_plural = _("Livres")

  def __str__(self):
      return str(self.nom) + '_Actif' + str(self.actif) + '_Id' + str(self.id) +  '_NbChapitres' + str(self.nbre_chapitres) + '_NbPages' + str(self.nbre_pages) + '_Corrige' + str(self.est_corrige) + '_Pays' + str(self.pays)# + '_RepEleve' + str(self.utilisateur.eleve.reputation) 



class TypeEpreuve(models.Model):
  rang = models.IntegerField(blank=False, null=True)
  nom = models.CharField(max_length=250, blank=False)
  aliases = models.CharField(max_length=250, blank=True, null=True)
  est_pour_eleves_dune_seule_ecole = models.BooleanField(default = False)
  description = models.TextField(blank=True, null=True)
  multiple = models.BooleanField(blank=False, default=False)
  niveaux = models.ManyToManyField(Niveau, blank=True, related_name = 'types_epreuves_niveaux')
  pays = models.ManyToManyField(Pays, blank=True, related_name = 'types_epreuves_pays')
  type_epreuve_parent = models.ForeignKey('self', on_delete = models.CASCADE, blank = True, null = True, related_name = 'sous_types_epreuves')
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self) :
    val = self.nom
    if(self.pays) :
      pays = self.pays.all()
      if(len(pays) > 0) :
        val = val + '_' + pays[0].nom + '_rang' + str(self.rang) + '_id' + str(self.id)
    return val
  
  class Meta:
    ordering = ['rang']



class PropositionTypeEpreuve(models.Model):
  class Etat(models.IntegerChoices):
        A_TRAITER = 0, "A_TRAITER"
        ACCEPTE = 1, "ACCEPTEE"
        REJETE = -1, "REJETEE"

  rang = models.IntegerField(blank=False, null=True)
  nom = models.CharField(max_length=250, blank=False)
  aliases = models.CharField(max_length=250, blank=True, null=True)
  etat = models.IntegerField(blank=True, default=Etat.A_TRAITER, choices=Etat.choices)
  est_pour_eleves_dune_seule_ecole  = models.BooleanField(default = False)
  description = models.TextField(blank=True, null=True)
  multiple = models.BooleanField(blank=False, default=False)
  niveaux = models.ManyToManyField(Niveau, blank=True, related_name = 'propositions_types_epreuves_niveaux')
  pays = models.ManyToManyField(Pays, blank=True, related_name = 'propositions_types_epreuves_pays')
  type_epreuve = models.OneToOneField(TypeEpreuve, on_delete=models.SET_NULL, related_name='proposition', blank=True, null=True)
  type_epreuve_parent = models.ForeignKey(TypeEpreuve, on_delete = models.CASCADE, blank = True, null = True, related_name = 'propositions_types_epreuves')
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self) :
    val = self.nom
    if(self.pays) :
      pays = self.pays.all()
      if(len(pays) > 0) :
        val = val + '_' + pays[0].nom + '_rang' + str(self.rang)
    return val
  
  class Meta:
    ordering = ['rang']



class PropositionEpreuve(models.Model):
  class Etat(models.IntegerChoices):
      A_TRAITER = 0, "A_TRAITER"
      ACCEPTE = 1, "ACCEPTEE"
      REJETE = -1, "REJETEE"
      SUCCES_EXECUTION = 2, "SCRIPT SUCCESS EXECUTION"
      PROBLEME_EXECUTION = -2, "SCRIPT ECHEC EXECUTION"
  
  titre = models.CharField(max_length=250, blank=True, null=True)
  numero = models.IntegerField(blank=False)
  annee_scolaire = models.CharField(max_length=9, blank=False)
  date_publication = models.DateField(null=True, blank=True)
  matieres = models.ManyToManyField(Matiere, blank=True)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  pays = models.ManyToManyField(Pays, blank=True)
  new_ecole_proposition = models.OneToOneField(PropositionEcole, on_delete=models.CASCADE, related_name='proposition_epreuve_new_ecole_proposition', blank=True, null=True)
  new_type_epreuve_proposition = models.OneToOneField(PropositionTypeEpreuve, on_delete=models.CASCADE, related_name='proposition_epreuve_new_type_epreuve_proposition', blank=True, null=True)
  ecole = models.ForeignKey(Ecole, on_delete=models.SET_NULL, related_name='propositions_epreuves_ecole', blank=True, null=True)
  type_epreuve = models.ForeignKey(TypeEpreuve, on_delete=models.SET_NULL, related_name='proposition_origine', blank=True, null=True)
  etat = models.IntegerField(blank=True, default=Etat.A_TRAITER, choices=Etat.choices)
  message = models.TextField(blank=True)
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=True, null=True)
  phone_number_author = models.CharField(max_length=20, blank=True, null=True)
  nbre_parties = models.IntegerField(blank=False, default=-1)
  nbre_pages = models.IntegerField(blank=False, default=-1)
  est_corrige = models.BooleanField(default=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  composition = models.JSONField(blank=True, null=True)

  class Meta:
      verbose_name = _("Proposition_Epreuve")
      verbose_name_plural = _("Propositions_Epreuves")

  def __str__(self):
      return str(self.id) + '_' #+ str(self.type_epreuve.nom) + '_Etat' + str(self.etat) + '_NbParties' + str(self.nbre_parties) + '_Corrige' + str(self.est_corrige) 
  
 

class Epreuve(models.Model):
  titre = models.CharField(max_length=250, blank=True, null=True)
  numero = models.IntegerField(blank=False)
  annee_scolaire = models.CharField(max_length=9, blank=False)
  actif = models.BooleanField(default=False)
  proposition_origine = models.OneToOneField(PropositionEpreuve, on_delete=models.SET_NULL, related_name='epreuve', blank=True, null=True)
  date_publication = models.DateField(null=True, blank=True)
  matieres = models.ManyToManyField(Matiere, blank=True)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  pays = models.ManyToManyField(Pays, blank=True)
  ecole = models.ForeignKey(Ecole, on_delete=models.SET_NULL, blank=True, null=True)
  type_epreuve = models.ForeignKey(TypeEpreuve, on_delete=models.SET_NULL, blank=True, null=True)
  nbre_parties = models.IntegerField(blank=False, default=-1)
  nbre_pages = models.IntegerField(blank=False, default=-1)
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=True, null=True)
  est_corrige = models.BooleanField(default=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  composition = models.JSONField(blank=True, null=True)


  class Meta:
      verbose_name = _("Epreuve")
      verbose_name_plural = _("Epreuves")

  def __str__(self):
      return str(self.id) + '_' #+ str(self.type_epreuve.nom) + '_Actif' + str(self.actif) + '_NbParties' + str(self.nbre_parties) + '_Corrige' + str(self.est_corrige) 
  


class Document(models.Model):
    image = models.ImageField(upload_to = 'images/epreuves', blank=True, null=True)
    pdf = models.FileField(upload_to = 'fichiers/epreuves', blank=True, null=True)
    numero = models.IntegerField(blank = False, null = False)
    epreuve = models.ForeignKey(Epreuve, on_delete = models.SET_NULL, blank=True, null=True, related_name = 'documents')
    proposition_epreuve = models.ForeignKey(PropositionEpreuve, on_delete = models.SET_NULL, blank=True, null=True, related_name = 'documents')
        
    """class Meta:
      ordering = ['numero']"""

    def __str__(self):
      return 'Epreuve' + '_Id' + str(self.id) + '_N°' + str(self.numero)# + str(self.epreuve.id) 
    
    


class Partie(models.Model):
    class CATEGORY(models.IntegerChoices):
      UNKNOWN = 0, 'Unknown'
      SOUS_PARTIE = 1, 'Sous-parties'
      CHAPITRE = 2, 'Chapitre'
      EXO=3, 'Exo'
    
    nom = models.CharField(max_length=255, blank=True, null=True)
    rang = models.IntegerField(blank=False, null=False)
    titre = models.CharField(max_length=255, blank=True, null=True)
    partie_parente = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True, related_name='sous_parties')
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, blank=True, null=True, related_name='parties')
    epreuve = models.ForeignKey(Epreuve, on_delete=models.CASCADE, blank=True, null=True, related_name='parties')
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    number_of_children = models.IntegerField(default=-1) 
    ouverture_solution = models.BooleanField(default=True)
    children_category = models.IntegerField(blank=False, choices=CATEGORY.choices, default=CATEGORY.UNKNOWN)
    category = models.IntegerField(blank=False, choices=CATEGORY.choices, default=CATEGORY.UNKNOWN)
    extra_data = models.JSONField(blank=True, null=True)

    def __str__(self):
      partie = None
      if (self.partie_parente):
         partie = self.partie_parente
      else:
         partie = self
      while (partie and partie.partie_parente):
         partie = partie.partie_parente

      documentation_name = ""
      if (partie.livre):
        documentation_name = '_Livre' + partie.livre.nom + '_IdLivre' + str(partie.livre.id)
      elif (partie.epreuve) and partie.epreuve.type_epreuve:
        documentation_name = '_stEpreuve' + partie.epreuve.type_epreuve.nom + '_IdEpreuve' + str(partie.epreuve.id)

      
      return 'Category' + str(partie.category) + documentation_name + '_nom' + str(self.nom) + '_titre' + str(self.titre) + '_rang' + str(self.rang) + '_id' + str(self.id)
   

class Solution(models.Model):

  class Carton(models.IntegerChoices):
    VERT = 1
    ROUGE = 2
    BLANCHE = 0

  class Retribution(models.IntegerChoices):
    SOLUTION_UP_VOTED = 20
    SOLUTION_DOWN_VOTED = -20
    SOLUTION_ALERTED = -100
    SOLUTION_CHAMPION = 100
    SOLUTION_ADD = 1
    SOLUTION_DELETE = -1
    APPROUVED_VOTE = 2
    UNAPPROUVED_VOTE = -2


  class Camera(models.IntegerChoices):
    EXPO_CAMERA = 1
    PERSONAL_CAMERA = 2

  class OrderingStrategy(models.IntegerChoices):
    NB_VOTE = 1
    HASARD = 2
    RECENCE = 3
    REPUTATION = 4

  MAX_SOLUTION = 100
  SEUIL_NETTOYAGE_TRACE = -1000
  SEUIL_AUTH_VOTE_MATIERE = -100
  SEUIL_DESACTIVATION = -100
  SEUIL_RETRIBUTION = 20
  SEUIL_SIGNALEMENT = 20
  SEUIL_VOTE = 1000
  TAUX_LIMITE_SIGNALEMENT = 0.3
    
  partie = models.ForeignKey(Partie, related_name='solutions', on_delete=models.CASCADE, blank=False, null=True)
  pays = models.ForeignKey(Pays, on_delete=models.SET_NULL, blank=True, null=True)
  score = models.IntegerField(blank=True, default=0)
  nb_telechargements = models.IntegerField(blank=True, default=0)
  vues = models.TextField(blank=True, default=";;;;;;;;;;;;;;;;;;;")
  nb_vues = models.IntegerField(blank=True, default=0)
  signalements = models.TextField(blank=True, default=";;;;;;;;;;;;;;;;;;;")
  nb_signalements = models.IntegerField(blank=True, default=0)
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=False, null=True)
  alerted_at = models.DateTimeField(blank=True, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  camera = models.IntegerField(blank=False, choices=Camera.choices)
  active = models.BooleanField(blank=True, default=True)
  champion = models.BooleanField(blank=True, default=False)
  carton = models.IntegerField(blank=False, choices=Carton.choices, default=Carton.BLANCHE)

  class Meta:
      verbose_name = _("Solution")
      verbose_name_plural = _("Solutions")

  def __str__(self):
      return str(self.id)
      """titre = ""
      if self.utilisateur.username:
        titre = titre + str(self.id) + '_Cart' + str(self.carton) + '_Act' + str(self.active) + '_Sig' + str(self.nb_signalements) + '_Vues' + str(self.nb_vues) + '_Votes' + str(self.score) + '_@' + str(self.utilisateur.username) + '_Livre'  + '_Partie' + '_Utilisateur' + str(self.utilisateur.first_name) + '_Pays' + str(self.indicatif) + '_Niveau' + str(self.utilisateur.eleve.niveau.nom) + '_Classe' + str(self.utilisateur.eleve.classe.nom)
      else:
        titre = titre + str(self.id) + '_Cart' + str(self.carton) + '_Act' + str(self.active) + '_Sig' + str(self.nb_signalements) + '_Vues' + str(self.nb_vues) + '_Votes' + str(self.score) + '_@student' + str(self.utilisateur.id) + '_Livre' + str(self.exo.chapitre.livre.nom) + '_Chap' + str(self.exo.chapitre.numero) + '_Exo' + str(self.exo.numero) + '_Utilisateur' + str(self.utilisateur.first_name) + '_Pays' + str(self.indicatif) + '_Niveau' + str(self.utilisateur.eleve.niveau.nom) + '_Classe' + str(self.utilisateur.eleve.classe.nom)

      if self.utilisateur.eleve.branche:
         titre = titre + self.utilisateur.eleve.branche.nom
      return titre"""
  
class PhotoSolution(models.Model):
  solution = models.ForeignKey(Solution, related_name='photos', on_delete=models.CASCADE, blank=False)
  numero = models.IntegerField(blank=False) 
  url = models.ImageField(upload_to='images/solutions', blank=False)

  def __str__(self):
      return 'Sol' + str(self.solution.id) + '_Photo' + str(self.numero) + '_Id' + str(self.id)
  


class VARSolution(models.Model):
  solution = models.OneToOneField(Solution, related_name='VAR', on_delete=models.CASCADE, blank=False, null=False)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
      return 'Sol' + str(self.solution.id) + '_Partie' + str(self.solution.partie) + '_Utilisateur' + str(self.solution.utilisateur.first_name) + '_Pays' + str(self.solution.utilisateur.indicatif) + '_Niveau' + str(self.solution.utilisateur.eleve.niveau.nom) 
  

class AutomatedShortList(models.Model):
  livresShortList = models.JSONField(null=False, blank=False)
  epreuvesShortList = models.JSONField(null=False, blank=False)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  def __str__(self):
      return str(self.id)
  

class Vote (models.Model):
  class Carton(models.IntegerChoices):
    VERT = 1
    ROUGE = -1
  carton = models.IntegerField(blank=False, choices=Carton.choices)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=False, null=True)
  solution = models.ForeignKey(Solution, related_name='votes', on_delete=models.CASCADE, blank=False)

  def __str__(self):
      if self.solution and self.solution.utilisateur and self.solution.utilisateur.username:
        return str(self.id) + '_Cart' + str(self.carton) + '_De' + self.utilisateur.email + '_A@' + self.solution.utilisateur.username + '_Sol' + str(self.solution.id)
      elif self.solution and self.solution.utilisateur:
        return str(self.id) + '_Cart' + str(self.carton) + '_De' + self.utilisateur.email + '_A@student' + str(self.solution.utilisateur.id) + '_Sol' + str(self.solution.id)
      else:
        return str(self.id)
  



class Dossier(models.Model):
  class Camera(models.IntegerChoices):
    EXPO_CAMERA = 1
    PERSONAL_CAMERA = 2

  class Etat(models.IntegerChoices):
    EN_COURS_DE_TRAITEMENT = 0
    TRAITE = 1
    
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, blank=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  camera = models.IntegerField(blank=False, choices=Camera.choices)
  etat = models.IntegerField(blank=True, default=Etat.EN_COURS_DE_TRAITEMENT, choices=Etat.choices)
  statut = models.ForeignKey(Statut, on_delete=models.SET_NULL, blank=False, null=True) 
  prior_authorizations = models.TextField(blank=False)
  message = models.TextField(blank=True, null=True)

  def __str__(self):
      return str(self.id) + '_' + self.utilisateur.email + '_Rang' + str(self.statut.rang) + '_Etat' + str(self.etat) + '_RepEleve' + str(self.utilisateur.eleve.reputation) + '_Pass' + str(self.utilisateur.passPaid)




class PhotoDocument(models.Model):
  dossier = models.ForeignKey(Dossier, related_name='photos', on_delete=models.CASCADE, blank=False)
  numero = models.IntegerField(blank=False) 
  url = models.ImageField(upload_to='images/dossiers', blank=False)

  def __str__(self):
      return 'Dos' + str(self.dossier.id) + '_Num' + str(self.numero)  + '_' + self.dossier.utilisateur.email
  

class StoresLink(models.Model):
    playStoreLink = models.URLField(blank=True, null=True, default='')
    appStoreLink = models.URLField(blank=True, null=True, default='')
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)




class Celebrity(models.Model):
    class Usage(models.IntegerChoices):
        POST_SOLUTION = 1, 'Solution'
        BUY_SOMETHING = 2, 'Buy'
        POST_BULLETIN = 3, 'Bulletin'
        PAY_PASS_ELEVE = 4, 'Pass ELEVE'
        PAY_PASS_PROFESSEUR = 5, 'Pass PROFESSEUR'

    active = models.BooleanField(default=True)
    title = models.CharField(max_length=250, blank=False, null=False)
    name = models.CharField(max_length=250, blank=False, null=False)
    data = models.JSONField(null=False, blank=False)
    photo = models.ImageField(upload_to='images/celebrities', blank=False, null=False)
    usage = models.IntegerField(choices=Usage.choices)
    true_speech = models.BooleanField()

    class Meta:
      verbose_name = _("Celebrity")
      verbose_name_plural = _("Celebrities")

    def __str__(self):
      return self.name + '  (active' + str(self.active) + ' & trueSpeech' + str(self.true_speech) + ' & usage' + str(self.usage) + ')' 
    

class EcoluxCompany (models.Model):
    telephone_shop = models.JSONField(blank=True, null=True)
    telephone_prof = models.JSONField(blank=True, null=True)
    telephone_contact = models.JSONField(blank=True, null=True)
    tendances_prof = models.JSONField(blank=True, null=True)

    class Meta:
      verbose_name = _("EcoluxCompany")
      verbose_name_plural = _("EcoluxCompanies")

class GlobalData (models.Model):
    app_background_image = models.ImageField(blank=True, null=True)
    app_background_image_resize_mode = models.CharField(blank=True, null=True, max_length=30)
    similar_color_to_background_image = models.CharField(blank=True, null=True, max_length=30)
    font_color_on_background_image = models.CharField(blank=True, null=True, max_length=30)
    background_color_on_background_image = models.CharField(blank=True, null=True, max_length=30)
    font_color_on_background_color = models.CharField(blank=True, null=True, max_length=30)
    background_color_on_background_image_2 = models.CharField(blank=True, null=True, max_length=30)
    background_color_on_background_image_3 = models.CharField(blank=True, null=True, max_length=30)
    font_color_on_background_color_2 = models.CharField(blank=True, null=True, max_length=30)
    font_color_on_background_color_3 = models.CharField(blank=True, null=True, max_length=30)
    font_color_on_background_image_2 = models.CharField(blank=True, null=True, max_length=30)
    font_color_on_background_image_3 = models.CharField(blank=True, null=True, max_length=30)

    desk_image = models.ImageField(blank=True, null=True)

    class Meta:
      verbose_name = _("GlobalData")
      verbose_name_plural = _("GlobalData")



"""def custom_delete_method(self):
    epreuve = Epreuve.objects.filter(proposition_origine__id = self.id).first()
    if not (epreuve and epreuve.documents and (len(epreuve.documents.all()) > 0)):
      if self.documents:
        for doc in self.documents.all():
          if doc.pdf:
            default_storage.delete(doc.pdf.path)
          if doc.image:
            default_storage.delete(doc.image.path)"""


class z1_classement_apport_de_docs(models.Model):
    rank = models.IntegerField(blank = True, null = True, db_index = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    
    
class z1_classement_apport_de_cahiers(models.Model):
    rank = models.IntegerField(blank = True, null = True, db_index = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    

class z1_classement_mise_en_contact_precieuse(models.Model):
    rank = models.IntegerField(blank = True, null = True, db_index = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    

class z1_classement_partage_de_solution(models.Model):
    rank = models.IntegerField(blank = True, null = True, db_index = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    last_score = models.IntegerField(default= 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_solution_at = models.DateTimeField(blank=True, null=True)
    nb_solutions = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    

class z1_classement_invitation_eleves(models.Model):
    rank = models.IntegerField(blank = True, null = True, db_index = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    
class z1_classement_invitation_professeurs(models.Model):
    rank = models.IntegerField(blank = True, null = True, db_index = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val

    class Meta:
      ordering = ['rank']
      

class z1_classement_production_de_videos_scientifiques(models.Model):
    rank = models.IntegerField(blank = True, null = True, db_index = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val

    class Meta:
      ordering = ['rank']


class ActForAll(models.Model):
    class ActionScore():
        APPORT_DOC = 2
        APPORT_CAHIER = 100
        MISE_EN_CONTACT_PRECIEUSE = 5
        PARTAGE_SOLUTION = 1
        INVITATION_ELEVE = 1
        INVITATION_PROF = 2
        PRODUCTION_VIDEO_SCIENTIFIQUE = 100

    class ActionName(models.TextChoices):
        APPORT_DOC = 'Apport Document'
        APPORT_CAHIER = 'Apport Cahier'
        MISE_EN_CONTACT_PRECIEUSE = 'Mise en contact précieuse'
        PARTAGE_SOLUTION = 'Partage solution'
        INVITATION_ELEVE = 'Invitation Eleve'
        INVITATION_PROF = 'Invitation prof'
        PRODUCTION_VIDEO_SCIENTIFIQUE = 'Production video scientifique'

    class ActionVisibility(models.IntegerChoices):
        PUBLIC = 1
        PROTECTED = 2
        PRIVATE = 3
    
    action_name = models.CharField(choices=ActionName.choices, max_length=100)
    rank = models.IntegerField(unique=True)
    visibility = models.IntegerField(choices=ActionVisibility.choices)
    action_consigne = models.TextField()
    isContactable = models.BooleanField(default=False)
    
    def __str__ (self):
        val = self.action_name + " ("+ str(self.rank) + ")"
        if self.visibility == ActForAll.ActionVisibility.PUBLIC:
           val = val + " Public"
        elif self.visibility == ActForAll.ActionVisibility.PROTECTED:
           val = val + " Protected"
        elif self.visibility == ActForAll.ActionVisibility.PRIVATE:
           val = val + " Private"

        return val
         
    
    class Meta:
      verbose_name = _("ActForAll")
      verbose_name_plural = _("ActForAll")
      ordering = ['rank']


class actforall_enregistrement_new_action(models.Model):
    user = models.ForeignKey(Utilisateur, on_delete = models.CASCADE, blank= True, null = True)
    username = models.CharField(blank= True, null = True, max_length = 15)
    action = models.ForeignKey(ActForAll, on_delete = models.CASCADE, blank = False, null = False)
    multiplier = models.IntegerField(blank=False, null=False)
    date = models.DateTimeField(blank=False, null=False)
    reduction_en_pourcentage = models.IntegerField(blank=True, null=True, default=0)


class actforall_archive_actions(models.Model):
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    user = models.ForeignKey(Utilisateur, on_delete = models.CASCADE, blank = False, null = False)
    action = models.ForeignKey(ActForAll, on_delete = models.CASCADE, blank = False, null = False)
    multiplier = models.IntegerField(blank=False, null=False)
    date = models.DateTimeField(blank=False, null=False)


class z2_backup_classement_apport_de_docs(models.Model):
    rank = models.IntegerField(blank = True, null = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    
class z2_backup_classement_apport_de_cahiers(models.Model):
    rank = models.IntegerField(blank = True, null = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    

class z2_backup_classement_mise_en_contact_precieuse(models.Model):
    rank = models.IntegerField(blank = True, null = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']


class z2_backup_classement_partage_de_solution(models.Model):
    rank = models.IntegerField(blank = True, null = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    last_score = models.IntegerField(default= 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_solution_at = models.DateTimeField(blank=True, null=True)
    nb_solutions = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    

class z2_backup_classement_invitation_eleves(models.Model):
    rank = models.IntegerField(blank = True, null = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
    
class z2_backup_classement_invitation_professeurs(models.Model):
    rank = models.IntegerField(blank = True, null = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']


class z2_backup_classement_production_de_videos_scientifiques(models.Model):
    rank = models.IntegerField(blank = True, null = True)
    full_name = models.CharField(blank= False, null = False, max_length = 100)
    total_score = models.IntegerField(default = 0)
    username = models.CharField(blank = False, null = False, max_length = 15)
    last_action_date = models.DateTimeField()
    last_score = models.IntegerField(default= 0)
    number_of_action = models.IntegerField(default= 0)
    user = models.ForeignKey(Utilisateur, on_delete = models.SET_NULL, blank = True, null = True)
    pays = models.ForeignKey(Pays, on_delete = models.SET_NULL, blank = True, null = True)
    
    def __str__(self):
        val = str(self.rank) + " " + self.full_name
        if (self.pays and self.pays.nom):
            val = val + " " + self.pays.nom
        return val
    
    class Meta:
      ordering = ['rank']
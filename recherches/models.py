from django.db import models
from datetime import datetime
from django.contrib.postgres.fields import ArrayField
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import AbstractUser
from .custom_classes import CustomUserManager

class Pays(models.Model):
  indicatif = models.CharField(blank=False, unique=True, max_length=5)
  nom = models.CharField(blank=False, unique=True, max_length=250)
  code = models.CharField(blank=False, unique=True, max_length=7)
  tel = models.IntegerField(blank=False)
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
  groupe_equivalent = models.ForeignKey(GroupeEquivalent, on_delete=models.SET_NULL, blank=True, null=True, related_name='niveaux')
  description = models.TextField(blank=True)
  pays = models.ManyToManyField(Pays, blank=True)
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
  


class Ecole(models.Model):
  photo = models.ImageField(upload_to='images/ecoles', blank=True)
  nom = models.CharField(max_length=250, blank=False)
  aliases = models.CharField(max_length=250, blank=True)
  description = models.TextField(blank=True)
  pays = models.ForeignKey(
      Pays, on_delete=models.SET_NULL, blank=False, null=True)
  adresse = models.CharField(max_length=250, blank=True)
  gps = models.CharField(max_length=50, blank=True)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
    return self.nom + '_' + self.niveaux.all()[0].nom


''' class SousQuestion(models.Model):
  numero = models.IntegerField()
  titre = models.CharField(max_length=150, blank=False)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  #corrections = models.ManyToManyField(Propos_Correction, blank=True)

  class Meta:
      ordering = ("numero",)
      verbose_name = _("Sous Question")
      verbose_name_plural = _("Sous Questions")

  def __str__(self):
      return self.titre '''

''' class Question(models.Model):
  numero = models.IntegerField()
  titre = models.CharField(max_length=150, blank=False)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  sous_questions = models.ManyToManyField(SousQuestion, blank=True)
  #corrections = models.ManyToManyField(Propos_Correction, blank=True, null=True)

  class Meta:
      ordering = ("numero",)
      verbose_name = _("Question")
      verbose_name_plural = _("Questions")

  def __str__(self):
      return self.titre '''
    
# class Photos(models.Model):  
#   question = models.ForeignKey(
#         Question, on_delete=models.CASCADE, blank=True, null=True)
#   sous_question = models.ForeignKey(
#         SousQuestion, on_delete=models.CASCADE, blank=True, null=True)
#   updated_at = models.DateTimeField(auto_now=True)
#   created_at = models.DateTimeField(auto_now_add=True)

#   class Meta:
#     ordering = ['updated_at']


    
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
  tel = models.CharField(max_length=20, blank=False, null=False)
  indicatif = models.CharField(max_length=5, blank=False, null=False)
  password = models.CharField(max_length=250, blank=False)
  coordonnees_gps = models.JSONField(max_length=100, blank=True, null=True)
  infos_basic_updated_at = models.DateTimeField(auto_now_add=True)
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
  

class ProfilEleve(models.Model):  
  niveau = models.ForeignKey(Niveau, on_delete=models.SET_NULL, blank=False, null=True)
  mode_discret = models.BooleanField(blank=False, default=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  reputation = models.IntegerField(blank=True, default=0)
  nb_premiers_votes = models.IntegerField(blank=True, default=0)
  utilisateur = models.OneToOneField(Utilisateur, related_name='eleve', on_delete=models.CASCADE, blank=False, null=False)
  authorizations = models.ManyToManyField(Matiere, blank=True)  
  retributions = models.TextField(blank=True, default=";;;;;;;;;")


  def __str__(self):
      return str(self.id) + '_' + self.utilisateur.email + '_' + self.utilisateur.first_name + '_' + self.utilisateur.last_name


class Reputation(models.Model):  
  eleve = models.ForeignKey(ProfilEleve, related_name='reputations', on_delete=models.CASCADE, blank=False)
  matiere = models.ForeignKey(Matiere, related_name='reputations', on_delete=models.CASCADE, blank=False)
  score = models.IntegerField(blank=True, default=0)  

  class Meta:
    constraints = [
      models.UniqueConstraint(fields=['eleve', 'matiere'], name='unique_matiere_reputation')
    ]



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
  date_publication = models.DateTimeField(blank=True, null=True)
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
      ordering = ("nom",)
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
  date_publication = models.DateTimeField(blank=True, null=True)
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
  nbre_pages = models.IntegerField(blank=False)
  nbre_chapitres = models.IntegerField(default= -1)
  composition = models.JSONField(blank=True, null=True)


  class Meta:
      ordering = ("nom",)
      verbose_name = _("Livre")
      verbose_name_plural = _("Livres")

  def __str__(self):
      return str(self.nom) + '_Actif' + str(self.actif) + '_Id' + str(self.id) +  '_NbChapitres' + str(self.nbre_chapitres) + '_NbPages' + str(self.nbre_pages) + '_Corrige' + str(self.est_corrige) + '_Pays' + str(self.pays)# + '_RepEleve' + str(self.utilisateur.eleve.reputation) 
   

class PartieLivre(models.Model):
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
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    number_of_children = models.IntegerField(default=-1) 
    ouverture_solution = models.BooleanField(default=True)
    children_category = models.IntegerField(blank=False, choices=CATEGORY.choices, default=CATEGORY.UNKNOWN)
    category = models.IntegerField(blank=False, choices=CATEGORY.choices, default=CATEGORY.UNKNOWN)

    def __str__(self):
      partie = None
      if (self.partie_parente):
         partie = self.partie_parente
      else:
         partie = self
      while (partie and partie.partie_parente):
         partie = partie.partie_parente
      
      return 'Category' + str(partie.category) + '_Livre' + partie.livre.nom + '_IdLivre' + str(partie.livre.id) + '_Id' + str(self.id) + '_nom' + str(self.nom) + '_titre' + str(self.titre) + '_rang' + str(self.rang)  
   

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
    APPROUVED_VOTE = 1
    UNAPPROUVED_VOTE = -1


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
    
  partie = models.ForeignKey(PartieLivre, related_name='solutions', on_delete=models.CASCADE, blank=False, null=True)
  indicatif = models.CharField(max_length=5, blank=False, null=False)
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
      titre = ""
      if self.utilisateur.username:
        titre = titre + str(self.id) + '_Cart' + str(self.carton) + '_Act' + str(self.active) + '_Sig' + str(self.nb_signalements) + '_Vues' + str(self.nb_vues) + '_Votes' + str(self.score) + '_@' + str(self.utilisateur.username) + '_Livre' + str(self.exo.chapitre.livre.nom) + '_Chap' + str(self.exo.chapitre.numero) + '_Exo' + str(self.exo.numero) + '_Utilisateur' + str(self.utilisateur.first_name) + '_Pays' + str(self.indicatif) + '_Niveau' + str(self.utilisateur.eleve.niveau.nom) + '_Classe' + str(self.utilisateur.eleve.classe.nom)
      else:
        titre = titre + str(self.id) + '_Cart' + str(self.carton) + '_Act' + str(self.active) + '_Sig' + str(self.nb_signalements) + '_Vues' + str(self.nb_vues) + '_Votes' + str(self.score) + '_@student' + str(self.utilisateur.id) + '_Livre' + str(self.exo.chapitre.livre.nom) + '_Chap' + str(self.exo.chapitre.numero) + '_Exo' + str(self.exo.numero) + '_Utilisateur' + str(self.utilisateur.first_name) + '_Pays' + str(self.indicatif) + '_Niveau' + str(self.utilisateur.eleve.niveau.nom) + '_Classe' + str(self.utilisateur.eleve.classe.nom)

      if self.utilisateur.eleve.branche:
         titre = titre + self.utilisateur.eleve.branche.nom
      return titre
  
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
      return 'Sol' + str(self.solution.id) + '_Livre' + str(self.solution.exo.chapitre.livre.nom) + '_Utilisateur' + str(self.solution.utilisateur.first_name) + '_Pays' + str(self.solution.utilisateur.indicatif) + '_Niveau' + str(self.solution.utilisateur.eleve.niveau.nom) 
  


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
      if self.solution.utilisateur.username:
        return str(self.id) + '_Cart' + str(self.carton) + '_De' + self.utilisateur.email + '_A@' + self.solution.utilisateur.username + '_Sol' + str(self.solution.id)
      else:
        return str(self.id) + '_Cart' + str(self.carton) + '_De' + self.utilisateur.email + '_A@student' + str(self.solution.utilisateur.id) + '_Sol' + str(self.solution.id)

  

class TypeEpreuve(models.Model):
  rang = models.IntegerField(blank=False, null=True)
  nom = models.CharField(max_length=100, blank=False)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['rang']

  def __str__(self):
    return self.nom


class SousTypeEpreuve(models.Model):
  rang = models.IntegerField(blank=False, null=True)
  nom = models.CharField(max_length=250, blank=False)
  aliases = models.CharField(max_length=250, blank=True)
  description = models.TextField(blank=True)
  type = models.ForeignKey(
      TypeEpreuve, on_delete=models.CASCADE, blank=False, null=True)
  pays = models.ManyToManyField(Pays, blank=True)
  multiple = models.BooleanField(blank=False, default=False)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['rang']

  def __str__(self):
    return self.nom + '_' + self.niveaux.all()[0].nom


class Epreuve(models.Model):
  class Etat(models.IntegerChoices):
        EN_COURS_DE_TRAITEMENT = 0
        ACCEPTE = 1
        REJETE = -1
  matieres = models.ManyToManyField(Matiere, blank=True)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  pays = models.ManyToManyField(Pays, blank=True)
  ecole = models.ForeignKey(Ecole, on_delete=models.SET_NULL, blank=False, null=True)
  sous_type = models.ForeignKey(SousTypeEpreuve, on_delete=models.SET_NULL, blank=False, null=True)
  motif_rejet = models.CharField(max_length=250, blank=True)
  date_evaluation = models.DateField(null=True, blank=True)
  etat = models.IntegerField(blank=True, default=Etat.EN_COURS_DE_TRAITEMENT, choices=Etat.choices)
  numero = models.IntegerField(blank=False)
  annee_scolaire = models.CharField(max_length=9, blank=False)
  pdf = models.FileField(upload_to='fichiers/epreuves', blank=True)
  nbre_parties = models.IntegerField(blank=False)
  description = models.TextField(blank=True)
  est_corrige = models.BooleanField(default=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=True, null=True)

  class Meta:
      verbose_name = _("Epreuve")
      verbose_name_plural = _("Epreuves")

  def __str__(self):
      return str(self.id) + '_' + str(self.sous_type.nom) + '_Etat' + str(self.etat) + '_NbParties' + str(self.nbre_parties) + '_Corrige' + str(self.est_corrige)# + '_RepEleve' + str(self.utilisateur.eleve.reputation) 
  

class PhotoEpreuve(models.Model):
  epreuve = models.ForeignKey(Epreuve, related_name='photos', on_delete=models.CASCADE, blank=False)
  numero = models.IntegerField(blank=False) 
  url = models.ImageField(upload_to='images/epreuves', blank=False)

  def __str__(self):
      return 'Epreuve' + str(self.epreuve.id) + '_Photo' + str(self.numero) + '_Id' + str(self.id)
  
class PartieEpreuve(models.Model):
    epreuve = models.ForeignKey(Epreuve, related_name='epreuves', on_delete=models.CASCADE, blank=True)
    numero = models.IntegerField(blank=False)
    titre = models.CharField(max_length=150, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    nbre_exos = models.IntegerField(blank=True)

    class Meta:
      ordering = ("numero",)
    
    def __str__(self):
      return 'Epreuve ' + str(self.epreuve.id) + 'Partie ' + str(self.numero)
    
class ExoEpreuve(models.Model):
  partie = models.ForeignKey(PartieEpreuve, related_name='exos', on_delete=models.CASCADE, blank=True)
  numero = models.IntegerField(blank=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  ouverture_solution = models.BooleanField(default=True)

  class Meta:
      ordering = ("numero",) 
      verbose_name = _("ExoEpreuve")
      verbose_name_plural = _("ExoEpreuves")

  def __str__(self):
      return 'Epreuve ' + str(self.partie.numero) + '-Partie ' + str(self.partie.numero) + '-Exo ' + str(self.numero) 

class SolutionEpreuve(models.Model):

  class Carton(models.IntegerChoices):
    VERT = 1
    ROUGE = 2
    BLANCHE = 0

  class Retribution(models.IntegerChoices):
    SOLUTION_UP_VOTED = 20
    SOLUTION_DOWN_VOTED = -20
    SOLUTION_ALERTED = -100
    SOLUTION_CHAMPION = 100
    APPROUVED_VOTE = 1
    UNAPPROUVED_VOTE = -1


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
    
  exo = models.ForeignKey(ExoEpreuve, related_name='solutions', on_delete=models.CASCADE, blank=False)
  indicatif = models.CharField(max_length=5, blank=False, null=False)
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
      verbose_name = _("SolutionEpreuve")
      verbose_name_plural = _("SolutionEpreuves")

  def __str__(self):
      titre = ""
      if self.utilisateur.username:
        titre = titre + str(self.id) + '_Cart' + str(self.carton) + '_Act' + str(self.active) + '_Sig' + str(self.nb_signalements) + '_Vues' + str(self.nb_vues) + '_Votes' + str(self.score) + '_@' + str(self.utilisateur.username) + '_Epreuve' + str(self.exo.partie.epreuve.nom) + '_Partie' + str(self.exo.partie.numero) + '_Exo' + str(self.exo.numero) + '_Utilisateur' + str(self.utilisateur.first_name) + '_Pays' + str(self.indicatif) + '_Niveau' + str(self.utilisateur.eleve.niveau.nom) + '_Classe' + str(self.utilisateur.eleve.classe.nom)
      else:
        titre = titre + str(self.id) + '_Cart' + str(self.carton) + '_Act' + str(self.active) + '_Sig' + str(self.nb_signalements) + '_Vues' + str(self.nb_vues) + '_Votes' + str(self.score) + '_@student' + str(self.utilisateur.id) + '_Epreuve' + str(self.exo.partie.epreuve.nom) + '_Partie' + str(self.exo.partie.numero) + '_Exo' + str(self.exo.numero) + '_Utilisateur' + str(self.utilisateur.first_name) + '_Pays' + str(self.indicatif) + '_Niveau' + str(self.utilisateur.eleve.niveau.nom) + '_Classe' + str(self.utilisateur.eleve.classe.nom)

      if self.utilisateur.eleve.branche:
         titre = titre + self.utilisateur.eleve.branche.nom
      return titre
  
class PhotoSolutionEpreuve(models.Model):
  solution = models.ForeignKey(SolutionEpreuve, related_name='photos', on_delete=models.CASCADE, blank=False)
  numero = models.IntegerField(blank=False) 
  url = models.ImageField(upload_to='images/solutionEpreuves', blank=False)

  def __str__(self):
      return 'Sol' + str(self.solution.id) + '_Photo' + str(self.numero) + '_Id' + str(self.id)
  


class VARSolutionEpreuve(models.Model):
  solution = models.OneToOneField(SolutionEpreuve, related_name='VAR', on_delete=models.CASCADE, blank=False, null=False)
  created_at = models.DateTimeField(auto_now_add=True)

  def __str__(self):
      return 'Sol' + str(self.solution.id) + '_Epreuve' + str(self.solution.exo.partie.epreuve.nom) + '_Utilisateur' + str(self.solution.utilisateur.first_name) + '_Pays' + str(self.solution.utilisateur.indicatif) + '_Niveau' + str(self.solution.utilisateur.eleve.niveau.nom) 
  


class VoteEpreuve(models.Model):
  class Carton(models.IntegerChoices):
    VERT = 1
    ROUGE = -1
  carton = models.IntegerField(blank=False, choices=Carton.choices)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  utilisateur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, blank=False, null=True)
  solution = models.ForeignKey(SolutionEpreuve, related_name='votes', on_delete=models.CASCADE, blank=False)

  def __str__(self):
      if self.solution.utilisateur.username:
        return str(self.id) + '_Cart' + str(self.carton) + '_De' + self.utilisateur.email + '_A@' + self.solution.utilisateur.username + '_Sol' + str(self.solution.id)
      else:
        return str(self.id) + '_Cart' + str(self.carton) + '_De' + self.utilisateur.email + '_A@student' + str(self.solution.utilisateur.id) + '_Sol' + str(self.solution.id)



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


class GadgetsEcolux(models.Model):
   nom = models.CharField(null=False, blank=False, max_length=250)
   prix = models.FloatField(null=False, blank=False)
   visible = models.BooleanField(null=False, blank=False)
   disponible = models.BooleanField(null=False, blank=False)
   stock_bientot_epuise = models.BooleanField(null=False, blank=False)
   disponibilite_futur = models.DateTimeField(null=True, blank=True)


class PhotosGadget(models.Model):
   url = models.ImageField(upload_to='images/gadgets', blank=False)
   numero = models.IntegerField(blank=False)
   gadget = models.ForeignKey(GadgetsEcolux, on_delete=models.CASCADE, blank=False)

class CommandeGadget(models.Model):
   date = models.DateTimeField(auto_now_add=True)
   date_livraison_prevue = models.DateTimeField(null=True, blank=True)
   tel_client = models.CharField(null=False, blank=False, max_length=12)
   #adresse


      
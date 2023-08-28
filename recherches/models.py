from django.db import models
from datetime import datetime
from django.contrib.postgres.fields import ArrayField
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import AbstractUser
from .custom_classes import CustomUserManager

class Niveau(models.Model):
  rang = models.IntegerField(blank=False)
  nom = models.CharField(blank=False, max_length=250)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  class Meta:
    ordering = ['rang']
    #verbose_name = _("Niveau")
    #verbose_name_plural = _("Niveaux")

  def __str__(self):
    return self.nom


class Statut(models.Model):
  rang = models.IntegerField(blank=False)
  nom = models.CharField(blank=False, max_length=50)
  niveaux = models.ManyToManyField(Niveau, blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  class Meta:
    ordering = ['rang']

  def __str__(self):
    return self.nom
  


class Classe(models.Model):
  rang = models.IntegerField(blank=False)
  nom = models.CharField(max_length=100, blank=False)
  aliases = models.CharField(max_length=250, blank=True)#comma-separated values
  description = models.TextField(blank=True)
  niveau = models.ForeignKey(Niveau, on_delete=models.CASCADE, blank=False, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['rang', 'nom']

  def __str__(self):
    return self.nom


class Branche(models.Model):
  rang = models.IntegerField(blank=False)
  nom = models.CharField(max_length=50, blank=False)
  aliases = models.CharField(max_length=250, blank=True)
  description = models.TextField(blank=True)
  classe = models.ForeignKey(
        Classe, on_delete=models.CASCADE, blank=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['rang', 'classe']      
    #verbose_name = _("Branche")
    #verbose_name_plural = _("Branches")
    
  def __str__(self):
    return self.nom
  

  
class Photo(models.Model):
  numero = models.IntegerField(null=True, blank=True) 
  url = models.ImageField(upload_to='images/', blank=True)
  
class Categorie(models.Model):
  rang = models.IntegerField(blank=False, null=True)
  nom = models.CharField(max_length=100, blank=False)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  #matieres = models.ManyToManyField(Matiere, blank=True)

  # class Meta:
  #   ordering = ['rang', 'nom']

  def __str__(self):
    return self.nom

class Matiere(models.Model):
  rang = models.IntegerField(blank=False, null=True)
  photo = models.ImageField(upload_to='images/', blank=True)
  nom = models.CharField(max_length=50, blank=False)
  aliases = models.CharField(max_length=250, blank=True)
  description = models.TextField(blank=True)
  categorie = models.TextField(blank=True)
  # categorie = models.ForeignKey(
  #     Categorie, on_delete=models.CASCADE, blank=True, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  #class Meta:
   #ordering = ['rang', 'nom']

  def __str__(self):
    return self.nom
  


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
  tel = models.CharField(max_length=20, blank=False, unique=True)
  USERNAME_FIELD = 'tel'
  REQUIRED_FIELDS = ['indicatif', 'first_name', 'last_name'] #required for admin superuser creation

  objects = CustomUserManager()

  statut = models.ForeignKey(Statut, on_delete=models.SET_NULL, blank=False, null=True)
  branche = models.ForeignKey(Branche, on_delete=models.SET_NULL, blank=False, null=True)
  classe = models.ForeignKey(Classe, on_delete=models.SET_NULL, blank=False, null=True)
  niveau = models.ForeignKey(Niveau, on_delete=models.SET_NULL, blank=False, null=True)
  photo = models.ImageField(upload_to='images/', blank=True)
  first_name = models.CharField(max_length=200, blank=False)
  last_name = models.CharField(max_length=200, blank=False)
  username = models.CharField(max_length=50, blank=True, null=True)
  password = models.CharField(max_length=250, blank=False)
  coordonnees_gps = models.JSONField(max_length=100, blank=True, null=True)
  indicatif = models.CharField(max_length=5, blank=False, default='+221')
  mode_discret = models.BooleanField(blank=False, default=False)
  infos_basic_updated_at = models.DateTimeField(auto_now_add=True)
  nb_propositions = models.IntegerField(blank=True, default=0)
  nb_corrections = models.IntegerField(blank=True, default=0)
  note = models.IntegerField(blank=True, null=True)
  lisibilite = models.IntegerField(blank=True, null=True)
  explication = models.IntegerField(blank=True, null=True)
  score_classement = models.IntegerField(blank=True, default=0)
  tendance = models.IntegerField(blank=True, default=0)
  matieres = models.ManyToManyField(Matiere, blank=True, related_name='matieres')
  cours = models.ManyToManyField("salleDesProfs.Cours", blank=True, related_name='cours')
  # professeur = models.ForeignKey(
  #      "salleDesProfs.ProfilProfesseur", on_delete=models.CASCADE, blank=True, null=True, related_name='profs')


  # classe = models.ForeignKey(
  #     Classe, on_delete=models.CASCADE, blank=True, null=True)
  #notations = models.ManyToManyField(Notation, blank=True, null=True)

  #corrections = models.ManyToManyField(Propos_Correction, blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  
  class Meta:
      ordering = ("score_classement",)
      verbose_name = _("Utilisateur")
      verbose_name_plural = _("Utilisateurs")

  def __str__(self):
      return self.tel + '_' + self.first_name + '_' + self.last_name
  
class Notation(models.Model):
  nb_point = models.FloatField(blank=False)
  conformite = models.TextField(blank=False)
  completude = models.TextField(blank=False)
  lisibilite = models.IntegerField(blank=False)
  explication = models.IntegerField(blank=False)
  commentaire = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  utilisateur = models.ForeignKey(
      Utilisateur, on_delete=models.CASCADE, blank=True)
  class Meta:
    ordering = ['-nb_point']
    

  
def default_questions():
    return ['1', '2', '3']
    
class Propos_Correction(models.Model):
  #numero_questions = ArrayField(models.CharField(max_length=10), default=default_questions)
  nb_points = models.FloatField(blank=True, default=0)
  nb_correcteurs = models.IntegerField(blank=True, default=0)
  nb_signalements = models.IntegerField(blank=True, unique=False, default=0)
  nb_telechargements = models.IntegerField(blank=True, unique=False, default=0)
  photos = models.ManyToManyField(Photo, blank=True)
  notations = models.ManyToManyField(Notation, blank=True)
  utilisateur = models.ForeignKey(
      Utilisateur, on_delete=models.CASCADE, blank=True, null=True)
  lisibilite = models.FloatField(blank=True, default=0)
  explication = models.FloatField(blank=True, default=0)
  nb_conformite = models.IntegerField(blank=True, default=0)
  nb_inconformite = models.IntegerField(blank=True, default=0)
  nb_completude = models.IntegerField(blank=True, default=0)
  nb_incompletude = models.IntegerField(blank=True, default=0)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  meth_soumission = models.IntegerField(blank=True, default=0)
  active = models.BooleanField(default=False)

  class Meta:
    ordering = ['nb_telechargements']

class Exo(models.Model):
  numero = models.IntegerField()
  titre = models.CharField(max_length=150, blank=True)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  #questions = models.ManyToManyField(Question, blank=True)
  corrections = models.ManyToManyField(Propos_Correction, blank=True)
  #Utilisateurs = models.ManyToManyField(Utilisateur, blank=True)
  ouverture_solution = models.BooleanField(default=False)


  class Meta:
      ordering = ("numero",)
      verbose_name = _("Exo")
      verbose_name_plural = _("Exos")

  def __str__(self):
      return self.titre
    
class Chapitre(models.Model):
    titre = models.CharField(max_length=150, blank=False)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    exos = models.ManyToManyField(Exo, blank=True)
    nbre_exos = models.IntegerField(blank=True)


    class Meta:
      ordering = ("titre",)
      verbose_name = _("Chapitre")
      verbose_name_plural = _("Chapitres")
    




class Livre(models.Model):
  couverture = models.ImageField(upload_to='images/', blank=True)
  nom = models.CharField(max_length=50, blank=False)
  aliases = models.CharField(max_length=50, blank=True)
  date_publication = models.DateTimeField(auto_now=True)
  description = models.TextField(blank=True)
  est_corrige = models.BooleanField(default=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  chapitres = models.ManyToManyField(Chapitre, blank=True)
  # Utilisateur = models.ForeignKey(
  #     Utilisateur, on_delete=models.CASCADE, blank=True, null=True)
  matieres = models.ManyToManyField(Matiere, blank=True)
  classes = models.ManyToManyField(Classe, blank=True)
  auteurs = models.CharField(max_length=250, blank=True)
  maison_edition = models.CharField(max_length=250, blank=True)
  motif_rejet = models.CharField(max_length=250, blank=True)
  date_evaluation = models.DateField(auto_now_add=True)
  etat = models.CharField(max_length=10, blank=True)
  nbre_chapitres = models.IntegerField(blank=True, default=0)

  class Meta:
      ordering = ("nom",)
      verbose_name = _("Livre")
      verbose_name_plural = _("Livres")

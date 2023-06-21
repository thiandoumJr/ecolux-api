from django.db import models
from datetime import datetime
from django.contrib.postgres.fields import ArrayField
from django.utils.translation import gettext_lazy as _
  
class Photo(models.Model):
  numero = models.IntegerField(null=True, blank=True) 
  url = models.ImageField(upload_to='images/', blank=True)

class Categorie(models.Model):
  nom = models.CharField(max_length=50, blank=False)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['updated_at', 'nom']

  def __str__(self):
    return self.nom

class Matiere(models.Model):
  photo = models.ImageField(upload_to='images/', blank=True)
  nom = models.CharField(max_length=50, blank=False)
  aliases = models.CharField(max_length=50, blank=True)
  description = models.TextField(blank=True)
  categorie = models.ForeignKey(
      Categorie, on_delete=models.CASCADE, blank=True, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['updated_at', 'nom']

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

      
    
class Eleve(models.Model):
  photo = models.ImageField(upload_to='images/', blank=True)
  nom = models.CharField(max_length=50, blank=True)
  prenom = models.CharField(max_length=50, blank=True)
  tel = models.CharField(max_length=50, blank=True)
  pseudo = models.CharField(max_length=50, blank=True)
  password = models.CharField(max_length=50, blank=True)
  coordonnees_gps = models.CharField(max_length=50, blank=True)
  indicatif = models.CharField(max_length=50, blank=True)
  mode_discret = models.BooleanField(default=False)
  infos_basic_updated_at = models.DateTimeField(auto_now=True)
  nb_propositions = models.IntegerField(blank=True, default=0)
  nb_corrections = models.IntegerField(blank=True, default=0)
  note = models.IntegerField(blank=True, default=0)
  lisibilite = models.IntegerField(blank=True, default=0)
  explication = models.IntegerField(blank=True, default=0)
  score_classement = models.IntegerField(blank=True, default=0)
  tendance = models.IntegerField(blank=True, default=0)

  # classe = models.ForeignKey(
  #     Classe, on_delete=models.CASCADE, blank=True, null=True)
  #notations = models.ManyToManyField(Notation, blank=True, null=True)

  #corrections = models.ManyToManyField(Propos_Correction, blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  
  class Meta:
      ordering = ("nom",)
      verbose_name = _("Eleve")
      verbose_name_plural = _("Eleves")

  def __str__(self):
      return self.nom
class Notation(models.Model):
  nb_point = models.FloatField(blank=True, unique=False, default=0)
  #nb_question = models.IntegerField(blank=True, unique=False, default=0)
  conformite = models.TextField(blank=True)
  completude = models.TextField(blank=True)
  lisibilite = models.IntegerField(blank=True, default=0)
  explication = models.IntegerField(blank=True, default=0)
  commentaire = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  eleve = models.ForeignKey(
      Eleve, on_delete=models.CASCADE, blank=True, null=True)
  class Meta:
    ordering = ['-nb_point']
    
class Classe(models.Model):
  rang = models.IntegerField(blank=False, unique=True)
  nom = models.CharField(max_length=50, blank=False)
  aliases = models.CharField(max_length=50, blank=True)
  description = models.TextField(blank=True)
  eleve = models.ForeignKey(
      Eleve, on_delete=models.CASCADE, blank=True, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['updated_at', 'nom']

  def __str__(self):
    return self.nom
  
def default_questions():
    return ['1', '2', '3']
    
class Propos_Correction(models.Model):
  #numero_questions = ArrayField(models.CharField(max_length=10), default=default_questions)
  nb_points = models.FloatField(blank=True, default=0)
  nb_correcteurs = models.IntegerField(blank=True, default=0)
  nb_telechargements = models.IntegerField(blank=True, unique=False, default=0)
  photos = models.ManyToManyField(Photo, blank=True)
  notations = models.ManyToManyField(Notation, blank=True)
  eleve = models.ForeignKey(
      Eleve, on_delete=models.CASCADE, blank=True, null=True)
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
  titre = models.CharField(max_length=150, blank=False)
  description = models.TextField(blank=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  #questions = models.ManyToManyField(Question, blank=True)
  corrections = models.ManyToManyField(Propos_Correction, blank=True)
  #eleves = models.ManyToManyField(Eleve, blank=True)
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
  nom = models.CharField(max_length=50, blank=True)
  aliases = models.CharField(max_length=50, blank=True)
  date_publication = models.DateTimeField(auto_now=True)
  description = models.TextField(blank=True)
  est_corrige = models.BooleanField(default=False)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  chapitres = models.ManyToManyField(Chapitre, blank=True)
  #matieres = models.ManyToManyField(Matiere, blank=True)
  #classes = models.ManyToManyField(Classe, blank=True)
  classes = models.CharField(max_length=250, blank=True)
  matieres = models.CharField(max_length=250, blank=True)
  auteurs = models.CharField(max_length=250, blank=True)
  maison_edition = models.CharField(max_length=250, blank=True)
  motif_rejet = models.CharField(max_length=250, blank=True)
  date_evaluation = models.DateField(auto_now_add=True)
  etat = models.CharField(max_length=10, blank=True)
  nbre_chapitres = models.IntegerField(blank=True, default=0)
  nbre_pages = models.IntegerField(blank=True, default=0)

  class Meta:
      ordering = ("nom",)
      verbose_name = _("Livre")
      verbose_name_plural = _("Livres")

# class Notation(models.Model):
#   nb_point = models.FloatField(blank=False, unique=False)
#   eleve = models.ForeignKey(
#         Eleve, on_delete=models.CASCADE, blank=True, null=True)
#   correction = models.ForeignKey(
#         Propos_Correction, on_delete=models.CASCADE, blank=True, null=True)
#   exo = models.ForeignKey(
#         Exo, on_delete=models.CASCADE, blank=True, null=True)
#   est_corrige = models.BooleanField(default=False)
#   updated_at = models.DateTimeField(auto_now=True)
#   created_at = models.DateTimeField(auto_now_add=True)
  
#   class Meta:
#     ordering = ['updated_at', 'nb_point']
  
  
class Branche(models.Model):
  rang = models.IntegerField(blank=False, unique=True)
  nom = models.CharField(max_length=50, blank=False)
  aliases = models.CharField(max_length=50, blank=True)
  description = models.TextField(blank=True)
  classe = models.ForeignKey(
        Classe, on_delete=models.CASCADE, blank=True, null=True)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['updated_at', 'nom']      
    verbose_name = _("Branche")
    verbose_name_plural = _("Branches")
    

  def __str__(self):
    return self.nom
from django.db import models
from enumchoicefield import ChoiceEnum, EnumChoiceField
from django.utils.translation import gettext_lazy as _

# Create your models here.

class Etablissement(models.Model):
  name = models.CharField(max_length=200, blank=True)
  
  class Meta:
        ordering = ("name",)
        verbose_name = _("Etablissement")
        verbose_name_plural = _("Etablissements")

  def __str__(self):
        return self.name

# class Photo(models.Model):
#   numero = models.IntegerField(null=True, blank=True) 
#   url = models.ImageField(upload_to='images/', blank=True)
  
# class Categorie(models.Model):
#   categorie = models.CharField(max_length=200, blank=True)
  
#   class Meta:
#       ordering = ("categorie",)
#       verbose_name = _("Categorie")
#       verbose_name_plural = _("Categories")

#   def __str__(self):
#       return self.name
  
# class Matiere(models.Model):
#   matiere = models.CharField(max_length=200, blank=True)
  
#   class Meta:
#       ordering = ("matiere",)
#       verbose_name = _("Matiere")
#       verbose_name_plural = _("Matieres")

#   def __str__(self):
#       return self.name

class EnumSexe(ChoiceEnum):
  homme = "homme"
  femme = "femme"
  
class EnumType(ChoiceEnum):
  maison = "à la maison"
  ligne = "en ligne"
  classe = "en classe"

class Etat(ChoiceEnum):
  zero = "0"
  un = "1"
  moins_un = "-1"

class ProfilProfesseur(models.Model):
  est_experimente = models.BooleanField(default=False)
  est_enseignant = models.BooleanField(default=False)
  est_disponible = models.BooleanField(default=False)
  est_identifie = models.BooleanField(default=False)
  est_autorise= models.BooleanField(default=False)
  date_soumission = models.DateTimeField(auto_now=True)
  date_validation = models.DateTimeField(auto_now=True)
  nom = models.CharField(max_length=50, blank=True)
  prenom = models.CharField(max_length=50, blank=True)
  #date_naissance = models.DateField(auto_now=True)
  lieu_naissance = models.CharField(max_length=200, blank=True)
  sexe = EnumChoiceField(enum_class=EnumSexe , default=EnumSexe.homme)
  adresse = models.CharField(max_length=200, blank=True)
  precision_adresse = models.CharField(max_length=200, blank=True)
  nin = models.CharField(max_length=50, blank=True)
  photo_profil = models.ImageField(upload_to='images/', blank=True)
  #fichier_autorisation = models.ImageField(upload_to='images/', blank=True)
  #fichier_autorisations = models.ManyToManyField("recherches.Photo", blank=True, related_name='autorisation_set')
  #categories = models.ManyToManyField(Categorie, blank=True, related_name='categories')
  matieres = models.ManyToManyField("recherches.Matiere", blank=True, related_name='mats')
  etablissement = models.ManyToManyField(Etablissement, blank=True, related_name='etablissement')
  annee_d_experience = models.IntegerField(blank=True, default=0)
  reference1 = models.CharField(max_length=200, blank=True)
  reference2 = models.CharField(max_length=200, blank=True)
  reference3 = models.CharField(max_length=200, blank=True)
  reference4 = models.CharField(max_length=200, blank=True)
  #fichier_piece_identite = models.ImageField(upload_to='images/', blank=True)
  fichier_piece_identites = models.ManyToManyField("recherches.Photo", blank=True, related_name='identite_set')
  fichier_residence = models.ImageField(upload_to='images/', blank=True)
  fichier_judiciaire_ou_honneur = models.ImageField(upload_to='images/', blank=True)
  token_paiement_frais = models.CharField(max_length=200, blank=True)
  ecoles_enseignees = models.CharField(max_length=200, blank=True)
  etat = EnumChoiceField(enum_class=Etat , default=Etat.zero)
  utilisateur = models.ForeignKey("recherches.Utilisateur", on_delete=models.CASCADE, null=True, blank=True, related_name='usrs')
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)

  class Meta:
      ordering = ("nom",)
      verbose_name = _("Professeur")
      verbose_name_plural = _("Professeurs")

  def __str__(self):
      return self.nom
    
class Cours(models.Model):
  type = EnumChoiceField(enum_class=EnumType , default=EnumType.maison)
  mensualite = models.FloatField(default=0, blank=True)
  nombreDePlaces = models.IntegerField(default=0, blank=True)
  lieu = models.CharField(max_length=200, blank=True)
  lien = models.CharField(max_length=200, blank=True)
  horaire = models.CharField(max_length=200, blank=True)
  est_visible = models.BooleanField(default=False)
  tout_les_enfants = models.BooleanField(default=False)
  plan = models.CharField(max_length=200, blank=True)
  est_ouvert = models.BooleanField(default=False)
  # user = models.ForeignKey(
        # "recherches.Utilisateur", on_delete=models.CASCADE, blank=True, null=True, related_name='users')
  matiere = models.ForeignKey("recherches.Matiere",  on_delete=models.CASCADE, blank=True, null=True)

  class Meta:
      ordering = ("lieu",)
      verbose_name = _("Cours")
      verbose_name_plural = _("Cours")

  def __str__(self):
      return self.lieu
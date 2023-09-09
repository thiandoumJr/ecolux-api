from django.db import models
#from enumchoicefield import ChoiceEnum, EnumChoiceField
from django.utils.translation import gettext_lazy as _

# Create your models here.

class Photo(models.Model):
  numero = models.IntegerField(null=True, blank=True) 
  url = models.ImageField(upload_to='images/', blank=True)

"""class EnumSexe(ChoiceEnum):
  homme = "homme"
  femme = "femme"
  
class Etat(ChoiceEnum):
  zero = "0"
  un = "1"
  moins_un = "-1 """

class ProfilProfesseur(models.Model):
  est_disponible = models.BooleanField(default=False)
  est_identifie = models.BooleanField(default=False)
  date_soumission = models.DateTimeField(auto_now=True)
  date_validation = models.DateTimeField(auto_now=True)
  nom = models.CharField(max_length=50, blank=True)
  prenom = models.CharField(max_length=50, blank=True)
  #date_naissance = models.DateField(auto_now=True)
  lieu_naissance = models.CharField(max_length=200, blank=True)
 # sexe = EnumChoiceField(enum_class=EnumSexe , default=EnumSexe.homme)
  adresse = models.CharField(max_length=200, blank=True)
  precision_adresse = models.CharField(max_length=200, blank=True)
  nin = models.CharField(max_length=50, blank=True)
  photo_profil = models.ImageField(upload_to='images/', blank=True)
  est_ensignaant_de_metier = models.BooleanField(default=False)
  dispose_autorisation_d_etat = models.BooleanField(default=False)
  #fichier_autorisation = models.ImageField(upload_to='images/', blank=True)
  fichier_autorisations = models.ManyToManyField(Photo, blank=True, related_name='autorisation_set')
  est_experimente = models.BooleanField(default=False)
  annee_d_experience = models.IntegerField(blank=True, default=0)
  reference1 = models.CharField(max_length=200, blank=True)
  reference2 = models.CharField(max_length=200, blank=True)
  reference3 = models.CharField(max_length=200, blank=True)
  reference4 = models.CharField(max_length=200, blank=True)
  #fichier_piece_identite = models.ImageField(upload_to='images/', blank=True)
  fichier_piece_identites = models.ManyToManyField(Photo, blank=True, related_name='identite_set')
  fichier_residence = models.ImageField(upload_to='images/', blank=True)
  fichier_judiciaire_ou_honneur = models.ImageField(upload_to='images/', blank=True)
  token_paiement_frais = models.CharField(max_length=200, blank=True)
  ecoles_enseignees = models.CharField(max_length=200, blank=True)
 # etat = EnumChoiceField(enum_class=Etat , default=Etat.zero)
  updated_at = models.DateTimeField(auto_now=True)
  created_at = models.DateTimeField(auto_now_add=True)
  
  class Meta:
      ordering = ("nom",)
      verbose_name = _("Professeur")
      verbose_name_plural = _("Professeurs")

  def __str__(self):
      return self.nom
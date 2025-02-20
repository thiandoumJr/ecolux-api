from recherches.models import (Utilisateur, PropositionEpreuve, Epreuve, PropositionLivre, Livre, Partie, PropositionEcole, Ecole
                               , PropositionTypeEpreuve, TypeEpreuve, Document)
from django.db.models import (Prefetch, Q)

def validate_propositions_from(self, username): 
  validate_books_propositions_from(username) 
  validate_epreuves_propositions_from(username)

def validate_books_propositions_from(self, username):
  propositions = PropositionLivre.objects.filter(Q(utilisateur__username = username) & Q(etat = PropositionLivre.Etat.A_TRAITER))
  for proposition in propositions:
    proposition.etat = PropositionLivre.Etat.ACCEPTEE
    proposition.save()

def validate_epreuves_propositions_from(self, username):
  propositions = PropositionEpreuve.objects.filter(Q(utilisateur__username = username) & Q(etat = PropositionEpreuve.Etat.A_TRAITER))
  for proposition in propositions:
    proposition.etat = PropositionEpreuve.Etat.ACCEPTEE
    proposition.save()


def run():
    print('Validating propositions!')
    validate_propositions_from("MT75")

from recherches.models import Utilisateur, PropositionLivre, Livre, PartieLivre
from exponent_server_sdk import (
    DeviceNotRegisteredError,
    PushClient,
    PushMessage,
    PushServerError,
    PushTicketError,
)
import os
import requests
from requests.exceptions import ConnectionError, HTTPError



def create_books_from_new_propositions():
    propositions_to_validate = PropositionLivre.objects.filter(
        etat=PropositionLivre.Etat.ACCEPTE, livre=None)
    
    for proposition in propositions_to_validate:
        livre = None
        try:
            livre = Livre.objects.create(
                couverture=proposition.couverture,
                nom=proposition.nom,
                aliases=proposition.aliases,
                proposition_origine=proposition,
                date_publication=proposition.date_publication,
                edition=proposition.edition,
                description=proposition.description,
                est_corrige=proposition.est_corrige,
                utilisateur=proposition.utilisateur,
                matieres=proposition.matieres,
                niveaux=proposition.niveaux,
                pays=proposition.pays,
                auteurs = proposition.auteurs,
                maison_edition = proposition.maison_edition,
                nbre_pages = proposition.nbre_pages,
                nbre_chapitres = proposition.nbre_chapitres,
                composition = proposition.parties
            )

            # Definir les parties recursivement
            indexed_composition = create_parties_list(livre.composition, livre=livre, partie_parente=None, rang=1)
            print(indexed_composition)
            print(livre.composition)

            livre.actif = True
            livre.save()
            
            proposition.etat = PropositionLivre.Etat.SUCCES_EXECUTION
            proposition.save()
        except Exception:
            if livre:
                livre.delete()
            proposition.etat = PropositionLivre.Etat.PROBLEME_EXECUTION
            proposition.save()



def create_parties_list(partie, livre, partie_parente, rang):
    new_composition = None
    
    if partie and livre and (rang > 0):
        if not partie.nom:
            partie.nom = None
        if not partie.titre:
            partie.titre = None
        
        number_of_children = 1
        if partie.sousParties:
            number_of_children = len(partie.sousParties)
        else:
            number_of_children = 0

        children_catogory = PartieLivre.CATEGORY.UNKNOWN
        if partie.children_category:
            children_catogory = partie.children_category

        category = PartieLivre.CATEGORY.UNKNOWN
        if partie.category:
            category = partie.category

        new_partie = PartieLivre.objects.create(
            nom=partie.nom,
            rang=rang,
            titre=partie.titre,
            partie_parente=partie_parente,
            livre=livre,
            number_of_children=number_of_children,
            children_catogory=children_catogory,
            category=category,
            ouverture_solution=True
        )

        new_composition = {}
        new_composition.nom = new_partie.nom
        new_composition.rang = new_partie.rang
        new_composition.titre = new_partie.titre
        new_composition.partie_parente = new_partie.partie_parente
        new_composition.livre = new_partie.livre
        new_composition.number_of_children = new_partie.number_of_children
        new_composition.children_category = new_partie.children_category
        new_composition.category = new_partie.category
        new_composition.ouverture_solution = new_partie.ouverture_solution

        if partie.sousParties:
            new_composition.sousParties = []
            index = 1
            for sousPartie in partie.sousParties:
                new_composition.sousParties.append(
                    create_parties_list(sousPartie, livre, partie, index)
                )
                index = index + 1

    return new_composition

def run():
    print('okay')
    create_books_from_new_propositions()
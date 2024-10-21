from recherches.models import Utilisateur, PropositionLivre, Livre, Partie
from requests.exceptions import ConnectionError, HTTPError




def create_parties_list(partie, livre, partie_parente, rang):
    new_composition = None
    
    print('outside')
    print(partie)
    print(type(partie))
    if partie and livre and (rang > 0):
        print('inside')
        print(partie)
        print(type(partie))
        if not 'nom' in partie:
            print('okaysss')
            partie['nom'] = None

        if not 'titre' in partie:
            print('okayzzz')
            partie['titre'] = None
        
        number_of_children = 0
        if 'sousParties' in partie:
            print('pppoooooooo')
            print(partie['sousParties'])
            print(type(partie['sousParties']))
            print('pppssssssss')
            number_of_children = len(partie['sousParties'])
        else:
            number_of_children = 0

        print(number_of_children)
        children_category = Partie.CATEGORY.UNKNOWN
        if 'children_category' in partie:
            children_category = partie['children_category']

        print(children_category)
        category = Partie.CATEGORY.UNKNOWN
        if 'category' in partie:
            category = partie['category']

        print(category)
        print('#################')
        new_partie = Partie.objects.create(
            nom=partie['nom'],
            rang=rang,
            titre=partie['titre'],
            partie_parente=partie_parente,
            livre=livre,
            number_of_children=number_of_children,
            children_category=children_category,
            category=category,
            ouverture_solution=True
        )

        print(new_partie)
        print(new_partie.nom)
        print(new_partie.rang)
        print(new_partie.titre)
        print(new_partie.partie_parente)

        new_composition = {}
        new_composition['id'] = new_partie.id
        new_composition['nom'] = new_partie.nom
        new_composition['rang'] = new_partie.rang
        new_composition['titre'] = new_partie.titre
        if new_partie and new_partie.partie_parente:
            new_composition['partie_parente'] = new_partie.partie_parente.id
        else:
            new_composition['partie_parente'] = None
        new_composition['livre'] = new_partie.livre.id
        new_composition['number_of_children'] = new_partie.number_of_children
        new_composition['children_category'] = new_partie.children_category
        new_composition['category'] = new_partie.category
        new_composition['ouverture_solution'] = new_partie.ouverture_solution

        print(")))))))))))))))))))")
        if 'sousParties' in partie:
            new_composition['sousParties'] = []
            index = 1
            for sousPartie in partie['sousParties']:
                new_composition['sousParties'].append(
                    create_parties_list(sousPartie, livre, new_partie, index)
                )
                index = index + 1

    return new_composition



def create_books_from_new_propositions():
    propositions_to_validate = PropositionLivre.objects.filter(etat=PropositionLivre.Etat.ACCEPTE, livre=None).prefetch_related('matieres', 'niveaux', 'pays')
    
    print(propositions_to_validate)
    for proposition in propositions_to_validate:
        livre = None
        try:
            print('trying')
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
                auteurs = proposition.auteurs,
                maison_edition = proposition.maison_edition,
                nbre_pages = proposition.nbre_pages,
                nbre_chapitres = proposition.nbre_chapitres,
                composition = proposition.composition
            )

            print('good livre')
            # Definir les parties recursivement
            indexed_composition = create_parties_list(livre.composition, livre=livre, partie_parente=None, rang=1)

            print(indexed_composition)
            print("\n\n\n\n")
            print(livre.composition)

            livre.composition = indexed_composition
            print("#############################")
            livre.matieres.set(proposition.matieres.all())
            livre.niveaux.set(proposition.niveaux.all())
            livre.pays.set(proposition.pays.all())
            
            livre.actif = True
            print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
            livre.save()
            print("&&&&&&&&&&&&&&&&&&&&&&&&&&")
            proposition.etat = PropositionLivre.Etat.SUCCES_EXECUTION
            proposition.save()
        except Exception as e:
            print(str(e))
            if livre:
                livre.delete()
            proposition.etat = PropositionLivre.Etat.ACCEPTE
            proposition.save()


def run():
    print('okay')
    create_books_from_new_propositions()
from recherches.models import (Utilisateur, PropositionEpreuve, Epreuve, Partie, PropositionEcole, Ecole
                               , PropositionTypeEpreuve, TypeEpreuve)
from requests.exceptions import ConnectionError, HTTPError




def create_parties_list(partie, epreuve, partie_parente, rang):
    new_composition = None
    
    print('outside')
    print(partie)
    print(type(partie))
    if partie and epreuve and (rang > 0):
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
            epreuve=epreuve,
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
        new_composition['epreuve'] = new_partie.epreuve.id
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
                    create_parties_list(sousPartie, epreuve, new_partie, index)
                )
                index = index + 1

    return new_composition



# Script to create Epreuve from PropositionEpreuve

def create_epreuves_from_new_propositions():
    propositions_to_validate = PropositionEpreuve.objects.filter(etat=PropositionEpreuve.Etat.ACCEPTE, epreuve=None).prefetch_related('matieres', 'niveaux', 'pays', 'new_ecole_proposition', 'new_type_epreuve_proposition')

    print(propositions_to_validate)
    for proposition in propositions_to_validate:
        epreuve = None
        try:
            print('trying')
            epreuve = Epreuve.objects.create(
                titre=proposition.titre,
                numero=proposition.numero,
                annee_scolaire=proposition.annee_scolaire,
                date_publication=proposition.date_publication,
                actif=False,
                proposition_origine=proposition,
                nbre_pages=proposition.nbre_pages,
                est_corrige=proposition.est_corrige,
                composition=proposition.composition
            )

            print('good epreuve')

            if (proposition.ecole):
                epreuve.ecole = proposition.ecole

            elif (proposition.new_ecole_proposition):
                if (proposition.new_ecole_proposition.etat == PropositionEcole.Etat.ACCEPTE):
                    ecole = Ecole.objects.create(
                        photo=proposition.new_ecole_proposition.photo,
                        nom=proposition.new_ecole_proposition.nom,
                        aliases=proposition.new_ecole_proposition.aliases,
                        localite=proposition.new_ecole_proposition.localite,
                        description=proposition.new_ecole_proposition.description,
                        pays=proposition.new_ecole_proposition.pays,
                        adresse=proposition.new_ecole_proposition.adresse,
                        proposition_origine=proposition.new_ecole_proposition,
                        localisation=proposition.new_ecole_proposition.localisation
                    )
                    epreuve.ecole = ecole
                else:
                    epreuve.delete()
                    proposition.etat = PropositionEpreuve.Etat.ACCEPTE
                    proposition.save()
                    continue
                
            if (proposition.type_epreuve):
                epreuve.type_epreuve = proposition.type_epreuve
            elif (proposition.new_type_epreuve_proposition):
                if (proposition.new_type_epreuve_proposition.etat == PropositionTypeEpreuve.Etat.ACCEPTE):
                    type_epreuve = TypeEpreuve.objects.create(
                        rang = proposition.new_type_epreuve_proposition.rang,
                        nom = proposition.new_type_epreuve_proposition.nom,
                        aliases = proposition.new_type_epreuve_proposition.aliases,
                        est_pour_eleves_dune_seule_ecole = proposition.new_type_epreuve_proposition.est_pour_eleves_dune_seule_ecole,
                        proposition_origine = proposition.new_type_epreuve_proposition,
                        description = proposition.new_type_epreuve_proposition.description,
                        multiple = proposition.new_type_epreuve_proposition.multiple,
                        type_epreuve_parent = proposition.new_type_epreuve_proposition.type_epreuve_parent
                    )

                    # Enregistrement de toute la hiérarchie des niveaux sélectionnés
                    niveaux_avec_parents = []
                    niveaux_uniques = []
                    if (proposition.new_type_epreuve_proposition.niveaux):
                        for niveau in proposition.new_type_epreuve_proposition.niveaux:
                            while (niveau):
                                niveaux_avec_parents.append(niveau)
                                niveau = niveau.niveau_parent

                        for niveau in niveaux_avec_parents:
                            found = False
                            for niv in niveaux_uniques:
                                if niv.id == niveau.id:
                                    found = True
                                    break
                            if not found:
                                niveaux_uniques.append(niveau)

                    type_epreuve.niveaux.add(*niveaux_uniques)
                    type_epreuve.pays.add(*proposition.new_type_epreuve_proposition.pays)
                    type_epreuve.save()
                else:
                    epreuve.delete()
                    proposition.etat = PropositionEpreuve.Etat.ACCEPTE
                    proposition.save()
                    continue
            else:
                epreuve.delete()
                proposition.etat = PropositionEpreuve.Etat.ACCEPTE
                proposition.save()
                continue



            # Definir les parties recursivement
            indexed_composition = create_parties_list(epreuve.composition, epreuve=epreuve, partie_parente=None, rang=1)

            print(indexed_composition)
            print("\n\n\n\n")
            print(epreuve.composition)

            epreuve.composition = indexed_composition
            print("#############################")
            epreuve.matieres.set(proposition.matieres.all())
            epreuve.niveaux.set(proposition.niveaux.all())
            epreuve.pays.set(proposition.pays.all())
            
            # documents
            epreuve.documents.add(*proposition.documents.all())

            # feu vert
            epreuve.actif = True
            print('feu vert @@@@@@@@@@')
            epreuve.save()
            print('&&&&&&&&&&&&&&')
            proposition.etat = PropositionEpreuve.Etat.SUCCES_EXECUTION
            proposition.save()
            
        except Exception as e:
            print(str(e))
            if epreuve:
                epreuve.delete()
            proposition.etat = PropositionEpreuve.Etat.ACCEPTE
            proposition.save()


def run():
    print('okay')
    create_epreuves_from_new_propositions()
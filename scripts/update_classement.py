from recherches.models import (actforall_enregistrement_new_action, actforall_archive_actions, ActForAll, z1_classement_apport_de_cahiers
                               , z1_classement_apport_de_docs, z1_classement_invitation_eleves, z1_classement_invitation_professeurs
                               , z1_classement_mise_en_contact_precieuse, z1_classement_partage_de_solution
                               , z1_classement_production_de_videos_scientifiques
                               , z2_backup_classement_apport_de_cahiers, z2_backup_classement_apport_de_docs
                               , z2_backup_classement_invitation_eleves, z2_backup_classement_invitation_professeurs
                               , z2_backup_classement_mise_en_contact_precieuse, z2_backup_classement_partage_de_solution
                               , z2_backup_classement_production_de_videos_scientifiques
                               , Pays, Utilisateur, Solution)
from django.db.models import (Prefetch, Q)
from django.forms.models import model_to_dict
from scripts.send_notifications import (send_notif_to_someone)
from datetime import timedelta
from django.utils import timezone


def update_classement_with_new_action():
    newActions = actforall_enregistrement_new_action.objects.all()
    for act in newActions:
        success=False
        actionScore = 0

        if (not(act and act.user)) and act.username:
            users = Utilisateur.objects.filter(username = act.username)
            if(len(users) == 1):
                act.user = users[0]

        if (act and act.user and act.date and act.action and (act.multiplier > 0) and (act.reduction_en_pourcentage >= 0) and (act.reduction_en_pourcentage <= 100)):
            if (act.action.action_name == ActForAll.ActionName.APPORT_DOC):
                actionScore = ActForAll.ActionScore.APPORT_DOC
                actual_actions = z1_classement_apport_de_docs.objects.filter(user = act.user)
                if (actual_actions and (len(actual_actions) == 1)):
                    actual_actions[0].full_name = actual_actions[0].user.first_name + " " + actual_actions[0].user.last_name
                    actual_actions[0].username = actual_actions[0].user.username
                    actual_actions[0].total_score = actual_actions[0].total_score + ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_action_date = act.date
                    actual_actions[0].number_of_action = actual_actions[0].number_of_action + 1
                    actual_actions[0].save()
                    success = True
                elif (actual_actions and (len(actual_actions) > 1)):
                    print("The user of id " + str(actual_actions[0].user.id) + " has multiple rows registred in the ranking for classement_apport_de_docs.")
                else:
                    z1_classement_apport_de_docs.objects.create(
                          full_name = act.user.first_name + " " + act.user.last_name
                        , username = act.user.username
                        , total_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , last_action_date = act.date
                        , last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , number_of_action = 1
                        , user = act.user
                        , pays = act.user.pays
                    )
                    success = True

            elif (act.action.action_name == ActForAll.ActionName.APPORT_CAHIER):
                actionScore = ActForAll.ActionScore.APPORT_CAHIER
                actual_actions = z1_classement_apport_de_cahiers.objects.filter(user = act.user)
                if (actual_actions and (len(actual_actions) == 1)):
                    actual_actions[0].full_name = actual_actions[0].user.first_name + " " + actual_actions[0].user.last_name
                    actual_actions[0].username = actual_actions[0].user.username
                    actual_actions[0].total_score = actual_actions[0].total_score + ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_action_date = act.date
                    actual_actions[0].number_of_action = actual_actions[0].number_of_action + 1
                    actual_actions[0].save()
                    success = True
                elif (actual_actions and (len(actual_actions) > 1)):
                    print("The user of id " + str(actual_actions[0].user.id) + " has multiple rows registred in the ranking for classement_apport_de_cahiers.")
                else:
                    z1_classement_apport_de_cahiers.objects.create(
                          full_name = act.user.first_name + " " + act.user.last_name
                        , username = act.user.username
                        , total_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , last_action_date = act.date
                        , last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , number_of_action = 1
                        , user = act.user
                        , pays = act.user.pays
                    )
                    success = True

            elif (act.action.action_name == ActForAll.ActionName.MISE_EN_CONTACT_PRECIEUSE):
                actionScore = ActForAll.ActionScore.MISE_EN_CONTACT_PRECIEUSE
                actual_actions = z1_classement_mise_en_contact_precieuse.objects.filter(user = act.user)
                if (actual_actions and (len(actual_actions) == 1)):
                    actual_actions[0].full_name = actual_actions[0].user.first_name + " " + actual_actions[0].user.last_name
                    actual_actions[0].username = actual_actions[0].user.username
                    actual_actions[0].total_score = actual_actions[0].total_score + ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_action_date = act.date
                    actual_actions[0].number_of_action = actual_actions[0].number_of_action + 1
                    actual_actions[0].save()
                    success = True
                elif (actual_actions and (len(actual_actions) > 1)):
                    print("The user of id " + str(actual_actions[0].user.id) + " has multiple rows registred in the ranking for classement_mise_en_contact_precieuse.")
                else:
                    z1_classement_mise_en_contact_precieuse.objects.create(
                          full_name = act.user.first_name + " " + act.user.last_name
                        , username = act.user.username
                        , total_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , last_action_date = act.date
                        , last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , number_of_action = 1
                        , user = act.user
                        , pays = act.user.pays
                    )
                    success = True
            
            elif (act.action.action_name == ActForAll.ActionName.INVITATION_ELEVE):
                actionScore = ActForAll.ActionScore.INVITATION_ELEVE
                actual_actions = z1_classement_invitation_eleves.objects.filter(user = act.user)
                if (actual_actions and (len(actual_actions) == 1)):
                    actual_actions[0].full_name = actual_actions[0].user.first_name + " " + actual_actions[0].user.last_name
                    actual_actions[0].username = actual_actions[0].user.username
                    actual_actions[0].total_score = actual_actions[0].total_score + ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_action_date = act.date
                    actual_actions[0].number_of_action = actual_actions[0].number_of_action + 1
                    actual_actions[0].save()
                    success = True
                elif (actual_actions and (len(actual_actions) > 1)):
                    print("The user of id " + str(actual_actions[0].user.id) + " has multiple rows registred in the ranking for classement_invitation_eleves.")
                else:
                    z1_classement_invitation_eleves.objects.create(
                          full_name = act.user.first_name + " " + act.user.last_name
                        , username = act.user.username
                        , total_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , last_action_date = act.date
                        , last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , number_of_action = 1
                        , user = act.user
                        , pays = act.user.pays
                    )
                    success = True

            elif (act.action.action_name == ActForAll.ActionName.INVITATION_PROF):
                actionScore = ActForAll.ActionScore.INVITATION_PROF
                actual_actions = z1_classement_invitation_professeurs.objects.filter(user = act.user)
                if (actual_actions and (len(actual_actions) == 1)):
                    actual_actions[0].full_name = actual_actions[0].user.first_name + " " + actual_actions[0].user.last_name
                    actual_actions[0].username = actual_actions[0].user.username
                    actual_actions[0].total_score = actual_actions[0].total_score + ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_action_date = act.date
                    actual_actions[0].number_of_action = actual_actions[0].number_of_action + 1
                    actual_actions[0].save()
                    success = True
                elif (actual_actions and (len(actual_actions) > 1)):
                    print("The user of id " + str(actual_actions[0].user.id) + " has multiple rows registred in the ranking for classement_invitation_professeurs.")
                else:
                    z1_classement_invitation_professeurs.objects.create(
                          full_name = act.user.first_name + " " + act.user.last_name
                        , username = act.user.username
                        , total_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , last_action_date = act.date
                        , last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , number_of_action = 1
                        , user = act.user
                        , pays = act.user.pays
                    )
                    success = True

            elif (act.action.action_name == ActForAll.ActionName.PRODUCTION_VIDEO_SCIENTIFIQUE):
                actionScore = ActForAll.ActionScore.PRODUCTION_VIDEO_SCIENTIFIQUE
                actual_actions = z1_classement_production_de_videos_scientifiques.objects.filter(user = act.user)
                if (actual_actions and (len(actual_actions) == 1)):
                    actual_actions[0].full_name = actual_actions[0].user.first_name + " " + actual_actions[0].user.last_name
                    actual_actions[0].username = actual_actions[0].user.username
                    actual_actions[0].total_score = actual_actions[0].total_score + ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                    actual_actions[0].last_action_date = act.date
                    actual_actions[0].number_of_action = actual_actions[0].number_of_action + 1
                    actual_actions[0].save()
                    success = True
                elif (actual_actions and (len(actual_actions) > 1)):
                    print("The user of id " + str(actual_actions[0].user.id) + " has multiple rows registred in the ranking for classement_production_de_videos_scientifiques.")
                else:
                    z1_classement_production_de_videos_scientifiques.objects.create(
                          full_name = act.user.first_name + " " + act.user.last_name
                        , username = act.user.username
                        , total_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , last_action_date = act.date
                        , last_score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                        , number_of_action = 1
                        , user = act.user
                        , pays = act.user.pays
                    )
                    success = True
        
            if (success):
                actforall_archive_actions.objects.create(
                    full_name = act.user.first_name + " " + act.user.last_name,
                    username = act.user.username,
                    date = act.date,
                    user = act.user,
                    action = act.action,
                    multiplier = act.multiplier,
                    score = ((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier)
                )

                try:
                    send_notif_to_someone(user=act.user, message="Bravo " + act.user.first_name + ", tu viens de marquer " + str((actionScore - (act.reduction_en_pourcentage * actionScore / 100)) * act.multiplier) + " points pour " + act.action.action_name + ".\n Merci à toi!")     
                except Exception as e:
                        print(str(e))
                        print('error sending notif for new action in actforall program')

                act.delete()
    

    #Reordonnancement
    """ => On exporte d'abord l'existant sur des tables après vidange
        => Réordonnancement
        => Par Pays, on selectionne, on réarrange, On crée une copie, On supprime l'ancien lot, On sauve la copie ordonné
        => à répéter sur toutes les tables """
    
    z2_backup_classement_apport_de_docs.objects.all().delete()
    no_located_objects = []
    for obj in z1_classement_apport_de_docs.objects.filter(pays = None):
        no_located_objects.append(z2_backup_classement_apport_de_docs(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z2_backup_classement_apport_de_docs.objects.bulk_create(no_located_objects)

    for pays in Pays.objects.all():
        ranking = z1_classement_apport_de_docs.objects.filter(pays = pays).order_by("-total_score")

        ranking_with_rank = []
        if len(ranking) > 0:
            current_scoring_index = ranking[0].total_score
            rank = 1
            counter_exeaequo = 0
            for index in range(0, len(ranking)):
                if (current_scoring_index == ranking[index].total_score):
                    counter_exeaequo = counter_exeaequo + 1
                else:
                    rank = rank + counter_exeaequo
                    counter_exeaequo = 1
                    current_scoring_index = ranking[index].total_score
                
                ranking_with_rank.append(z2_backup_classement_apport_de_docs(
                    rank = rank,
                    full_name = ranking[index].full_name,
                    total_score = ranking[index].total_score,
                    username = ranking[index].username,
                    last_action_date = ranking[index].last_action_date,
                    last_score = ranking[index].last_score,
                    number_of_action = ranking[index].number_of_action,
                    user = ranking[index].user,
                    pays = ranking[index].pays
                ))

        z2_backup_classement_apport_de_docs.objects.bulk_create(ranking_with_rank)

        ranking.all().delete()
    
    z1_classement_apport_de_docs.objects.all().delete()    
    backup_objects = []
    for obj in z2_backup_classement_apport_de_docs.objects.all():
        backup_objects.append(z1_classement_apport_de_docs(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z1_classement_apport_de_docs.objects.bulk_create(backup_objects)

    #---------------------------

    z2_backup_classement_apport_de_cahiers.objects.all().delete()
    no_located_objects = []
    for obj in z1_classement_apport_de_cahiers.objects.filter(pays = None):
        no_located_objects.append(z2_backup_classement_apport_de_cahiers(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z2_backup_classement_apport_de_cahiers.objects.bulk_create(no_located_objects)
    
    for pays in Pays.objects.all():
        ranking = z1_classement_apport_de_cahiers.objects.filter(pays = pays).order_by("-total_score")

        ranking_with_rank = []
        if len(ranking) > 0:
            current_scoring_index = ranking[0].total_score
            rank = 1
            counter_exeaequo = 0
            for index in range(0, len(ranking)):
                if (current_scoring_index == ranking[index].total_score):
                    counter_exeaequo = counter_exeaequo + 1
                else:
                    rank = rank + counter_exeaequo
                    counter_exeaequo = 1
                    current_scoring_index = ranking[index].total_score
                
                ranking_with_rank.append(z2_backup_classement_apport_de_cahiers(
                    rank = rank,
                    full_name = ranking[index].full_name,
                    total_score = ranking[index].total_score,
                    username = ranking[index].username,
                    last_action_date = ranking[index].last_action_date,
                    last_score = ranking[index].last_score,
                    number_of_action = ranking[index].number_of_action,
                    user = ranking[index].user,
                    pays = ranking[index].pays
                ))

        z2_backup_classement_apport_de_cahiers.objects.bulk_create(ranking_with_rank)

        ranking.all().delete()
    
    z1_classement_apport_de_cahiers.objects.all().delete()    
    backup_objects = []
    for obj in z2_backup_classement_apport_de_cahiers.objects.all():
        backup_objects.append(z1_classement_apport_de_cahiers(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z1_classement_apport_de_cahiers.objects.bulk_create(backup_objects)

    #---------------------------

    z2_backup_classement_invitation_eleves.objects.all().delete()
    no_located_objects = []
    for obj in z1_classement_invitation_eleves.objects.filter(pays = None):
        no_located_objects.append(z2_backup_classement_invitation_eleves(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z2_backup_classement_invitation_eleves.objects.bulk_create(no_located_objects)
    
    for pays in Pays.objects.all():
        ranking = z1_classement_invitation_eleves.objects.filter(pays = pays).order_by("-total_score")

        ranking_with_rank = []
        if len(ranking) > 0:
            current_scoring_index = ranking[0].total_score
            rank = 1
            counter_exeaequo = 0
            for index in range(0, len(ranking)):
                if (current_scoring_index == ranking[index].total_score):
                    counter_exeaequo = counter_exeaequo + 1
                else:
                    rank = rank + counter_exeaequo
                    counter_exeaequo = 1
                    current_scoring_index = ranking[index].total_score

                ranking_with_rank.append(z2_backup_classement_invitation_eleves(
                    rank = rank,
                    full_name = ranking[index].full_name,
                    total_score = ranking[index].total_score,
                    username = ranking[index].username,
                    last_action_date = ranking[index].last_action_date,
                    last_score = ranking[index].last_score,
                    number_of_action = ranking[index].number_of_action,
                    user = ranking[index].user,
                    pays = ranking[index].pays
                )) 

        z2_backup_classement_invitation_eleves.objects.bulk_create(ranking_with_rank)

        ranking.all().delete()
    
    z1_classement_invitation_eleves.objects.all().delete()    
    backup_objects = []
    for obj in z2_backup_classement_invitation_eleves.objects.all():
        backup_objects.append(z1_classement_invitation_eleves(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z1_classement_invitation_eleves.objects.bulk_create(backup_objects)

    #---------------------------

    z2_backup_classement_invitation_professeurs.objects.all().delete()
    no_located_objects = []
    for obj in z1_classement_invitation_professeurs.objects.filter(pays = None):
        no_located_objects.append(z2_backup_classement_invitation_professeurs(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z2_backup_classement_invitation_professeurs.objects.bulk_create(no_located_objects)
    
    for pays in Pays.objects.all():
        ranking = z1_classement_invitation_professeurs.objects.filter(pays = pays).order_by("-total_score")

        ranking_with_rank = []
        if len(ranking) > 0:
            current_scoring_index = ranking[0].total_score
            rank = 1
            counter_exeaequo = 0
            for index in range(0, len(ranking)):
                if (current_scoring_index == ranking[index].total_score):
                    counter_exeaequo = counter_exeaequo + 1
                else:
                    rank = rank + counter_exeaequo
                    counter_exeaequo = 1
                    current_scoring_index = ranking[index].total_score
            
                ranking_with_rank.append(z2_backup_classement_invitation_professeurs(
                    rank = rank,
                    full_name = ranking[index].full_name,
                    total_score = ranking[index].total_score,
                    username = ranking[index].username,
                    last_action_date = ranking[index].last_action_date,
                    last_score = ranking[index].last_score,
                    number_of_action = ranking[index].number_of_action,
                    user = ranking[index].user,
                    pays = ranking[index].pays
                )) 

        z2_backup_classement_invitation_professeurs.objects.bulk_create(ranking_with_rank)

        ranking.all().delete()
    
    z1_classement_invitation_professeurs.objects.all().delete()    
    backup_objects = []
    for obj in z2_backup_classement_invitation_professeurs.objects.all():
        backup_objects.append(z1_classement_invitation_professeurs(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z1_classement_invitation_professeurs.objects.bulk_create(backup_objects)


    #---------------------------

    z2_backup_classement_mise_en_contact_precieuse.objects.all().delete()
    no_located_objects = []
    for obj in z1_classement_mise_en_contact_precieuse.objects.filter(pays = None):
        no_located_objects.append(z2_backup_classement_mise_en_contact_precieuse(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z2_backup_classement_mise_en_contact_precieuse.objects.bulk_create(no_located_objects)
    
    for pays in Pays.objects.all():
        ranking = z1_classement_mise_en_contact_precieuse.objects.filter(pays = pays).order_by("-total_score")

        ranking_with_rank = []
        if len(ranking) > 0:
            current_scoring_index = ranking[0].total_score
            rank = 1
            counter_exeaequo = 0
            for index in range(0, len(ranking)):
                if (current_scoring_index == ranking[index].total_score):
                    counter_exeaequo = counter_exeaequo + 1
                else:
                    rank = rank + counter_exeaequo
                    counter_exeaequo = 1
                    current_scoring_index = ranking[index].total_score

                ranking_with_rank.append(z2_backup_classement_mise_en_contact_precieuse(
                    rank = rank,
                    full_name = ranking[index].full_name,
                    total_score = ranking[index].total_score,
                    username = ranking[index].username,
                    last_action_date = ranking[index].last_action_date,
                    last_score = ranking[index].last_score,
                    number_of_action = ranking[index].number_of_action,
                    user = ranking[index].user,
                    pays = ranking[index].pays
                )) 

        z2_backup_classement_mise_en_contact_precieuse.objects.bulk_create(ranking_with_rank)

        ranking.all().delete()
    
    z1_classement_mise_en_contact_precieuse.objects.all().delete()    
    backup_objects = []
    for obj in z2_backup_classement_mise_en_contact_precieuse.objects.all():
        backup_objects.append(z1_classement_mise_en_contact_precieuse(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z1_classement_mise_en_contact_precieuse.objects.bulk_create(backup_objects)

    #------------------------


    z2_backup_classement_production_de_videos_scientifiques.objects.all().delete()
    no_located_objects = []
    for obj in z1_classement_production_de_videos_scientifiques.objects.filter(pays = None):
        no_located_objects.append(z2_backup_classement_production_de_videos_scientifiques(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z2_backup_classement_production_de_videos_scientifiques.objects.bulk_create(no_located_objects)
    
    for pays in Pays.objects.all():
        ranking = z1_classement_production_de_videos_scientifiques.objects.filter(pays = pays).order_by("-total_score")

        ranking_with_rank = []
        if len(ranking) > 0:
            current_scoring_index = ranking[0].total_score
            rank = 1
            counter_exeaequo = 0
            for index in range(0, len(ranking)):
                if (current_scoring_index == ranking[index].total_score):
                    counter_exeaequo = counter_exeaequo + 1
                else:
                    rank = rank + counter_exeaequo
                    counter_exeaequo = 1
                    current_scoring_index = ranking[index].total_score
            
                ranking_with_rank.append(z2_backup_classement_production_de_videos_scientifiques(
                    rank = rank,
                    full_name = ranking[index].full_name,
                    total_score = ranking[index].total_score,
                    username = ranking[index].username,
                    last_action_date = ranking[index].last_action_date,
                    last_score = ranking[index].last_score,
                    number_of_action = ranking[index].number_of_action,
                    user = ranking[index].user,
                    pays = ranking[index].pays
                )) 

        z2_backup_classement_production_de_videos_scientifiques.objects.bulk_create(ranking_with_rank)

        ranking.all().delete()
    
    z1_classement_production_de_videos_scientifiques.objects.all().delete()    
    backup_objects = []
    for obj in z2_backup_classement_production_de_videos_scientifiques.objects.all():
        backup_objects.append(z1_classement_production_de_videos_scientifiques(
            rank=obj.rank,
            full_name=obj.full_name,
            total_score=obj.total_score,
            username=obj.username,
            last_action_date=obj.last_action_date,
            last_score=obj.last_score,
            number_of_action=obj.number_of_action,
            user=obj.user,
            pays=obj.pays
            # Note: Explicitly NOT including 'id' field
        ))
    z1_classement_production_de_videos_scientifiques.objects.bulk_create(backup_objects)

    #------------------------

    """Par Pays , selection d'éleves order by score"""
    #Update Profil Eleve models.py Solution Upload New
    z1_classement_partage_de_solution.objects.all().delete()
    for pays in Pays.objects.all():
        users = Utilisateur.objects.filter(Q(pays = pays) & ~Q(eleve = None) & Q(eleve__reputation__gt = 0)).order_by('-eleve__reputation')
        ranking = []
        if len(users) > 0:
            current_scoring_index = users[0].eleve.reputation
            rank = 1
            counter_exeaequo = 0
            for index in range(0, len(users)):
                if (current_scoring_index == users[index].eleve.reputation):
                    counter_exeaequo = counter_exeaequo + 1
                else:
                    rank = rank + counter_exeaequo
                    counter_exeaequo = 1
                    current_scoring_index = users[index].eleve.reputation

    
                last_score = 0
                last_monthly_solutions = Solution.objects.filter(utilisateur=users[index], created_at__gte = timezone.now()-timedelta(days=30), active=True)
                for sol in last_monthly_solutions:
                    last_score = last_score + sol.score
                    last_score = last_score + (len(last_monthly_solutions) * Solution.Retribution.SOLUTION_ADD)

                ranking.append(z1_classement_partage_de_solution(
                    rank = rank
                    , full_name = users[index].first_name + " " + users[index].last_name
                    , total_score = users[index].eleve.reputation
                    , last_score = last_score
                    , username = users[index].username
                    , last_solution_at = users[index].eleve.last_solution_at
                    , nb_solutions = users[index].eleve.nb_solutions
                    , user = users[index]
                    , pays = users[index].pays))
        z1_classement_partage_de_solution.objects.bulk_create(ranking)

    for position in z1_classement_partage_de_solution.objects.all():
        try:
            send_notif_to_someone(user = position.user, message = "Bravo " + position.user.first_name + 
                ", parmi nos grands solutionneurs d'exos, tu occupes la position n° " + str(position.rank) + 
                " avec un score total de " + str(position.total_score) + "point(s). La communauté te remercie :).")
        except Exception as e:
            print(str(e))
            print('error sending notif for user in solution ranking')
    


def run():
    print('Updating classement!')
    update_classement_with_new_action()

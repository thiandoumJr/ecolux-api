from django.contrib.auth import login, logout
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND,
    HTTP_200_OK,
    HTTP_201_CREATED
)
import requests, json
from django.db.models import (Prefetch, Q)
from rest_framework.pagination import PageNumberPagination
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from django.utils import timezone
from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework import permissions
from rest_framework import status
from rest_framework import views
from rest_framework.response import Response
from django.http import HttpResponse
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Image
from reportlab.lib.units import cm, inch
from django_filters.rest_framework import DjangoFilterBackend
from io import BytesIO
from reportlab.lib.units import inch
from PIL import Image as PILImage
from ecolux.settings import (APP_VERSION_IN_STORE, DEFAULT_FROM_EMAIL, ADDRESS_SERVER
                             , GMAIL_EMAIL_HOST, GMAIL_EMAIL_HOST_PASSWORD, GMAIL_EMAIL_HOST_USER
                             , DOMAIN_EMAIL_HOST, DOMAIN_EMAIL_HOST_PASSWORD, DOMAIN_EMAIL_HOST_USER, MAX_SHORT_LIST_SIZE)
from scripts.send_notifications import (send_notif_to_someone)
from django.core.mail import send_mail
from django.core.mail import EmailMessage, get_connection
from django.core.mail.backends.smtp import EmailBackend
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import make_msgid, formatdate
import uuid
from .custom_methods import (getListWithoutDuplicates, getListWithoutDuplicatedObject, est_multiple_de_100, est_multiple_de_200, select_random_celebrity)
from .models import (PhotoSolution, PhotoDocument, Categorie, Utilisateur, PropositionLivre, Livre, VARSolution, AutomatedShortList,
                     Matiere, Statut, Niveau, Solution, Vote, Dossier, ProfilEleve, Reputation, Pays, StoresLink, 
                     Partie, Celebrity, EcoluxCompany, PropositionEpreuve, Document, Epreuve, TypeEpreuve, PropositionTypeEpreuve,
                     Ecole, PropositionEcole, Localite, ProfilProfesseur, GlobalData, ActForAll,
                     z1_classement_apport_de_cahiers, z1_classement_apport_de_docs, z1_classement_partage_de_solution, 
                     z1_classement_mise_en_contact_precieuse, z1_classement_invitation_eleves, z1_classement_invitation_professeurs,
                     z1_classement_production_de_videos_scientifiques)

from .serializers import (
                          PropositionLivreSerializer,
                          LivreSerializer, LivreSerializer2,
                          MatiereSerializer, MatiereSerializer2,
                          UtilisateurSerializer,
                          SolutionSerializer,
                          SolutionSerializer2, SolutionSerializer3,
                          DossierSerializer,
                          CategorieSerializer,
                          VoteSerializer, VoteSerializer2,
                          PhotoSolutionSerializer,
                          UserSerializer, PartieSerializer,
                          StatutSerializer, VARSolutionSerializer,
                          NiveauSerializer, NiveauSerializerTreeDownUp, NiveauSerializerTreeUpDown, 
                          StoresLinkSerializer, CelebritySerializer, EcoluxCompanySerializer,
                          PropositionEpreuveSerializer, PropositionEpreuveSerializer2,
                          EpreuveSerializer, TypeEpreuveSerializer, EcoleSerializer, EcoleSerializer2,
                          LocaliteSerializer, LocaliteSerializer2, GlobalDataSerializer,
                          ActForAllSerializer,
                          z1_classement_apport_de_cahiers_serializer, z1_classement_apport_de_docs_serializer, z1_classement_partage_de_solution_serializer, 
                          z1_classement_mise_en_contact_precieuse_serializer, z1_classement_invitation_eleves_serializer, z1_classement_invitation_professeurs_serializer,
                          z1_classement_production_de_videos_scientifiques_serializer)

from .filters import (LivreFilter)
from datetime import timedelta
from paydunyaAPI.models import (Pass)





class EpreuveView(views.APIView) :
    def get(self, request, format= None) :
        user = request.user
        epreuveId = request.query_params.get('epreuve')
        if not(epreuveId is None):
            epreuveId = int(epreuveId)
        if(user and user.id and epreuveId) :
            try : 
                epreuve = Epreuve.objects.get(id = epreuveId)
                epreuveSerializer = EpreuveSerializer(epreuve, many = False, context={"request": request})
                return Response(epreuveSerializer.data, status = status.HTTP_200_OK)
            except Exception as e:
                print(str(e))
                return Response('error', status = status.HTTP_400_BAD_REQUEST)
        return Response ('error', status = status.HTTP_400_BAD_REQUEST)
        

# retourner les ids
class NouveauChallengeView(views.APIView):
    def get(self, request, format = None):
        print('&&&&&&&&&&&&&&&&&&&&&&&&&') 
        idPays = request.query_params.get('idPays')
        idTypeEpreuve = request.query_params.get('idTypeEpreuve')
        textTypeEpreuve = request.query_params.get('textTypeEpreuve')
        idEcole = request.query_params.get('idEcole')
        textEcole = request.query_params.get('textEcole')
        idNiveau = request.query_params.get('idNiveau')
        annee = request.query_params.get('annee')
        idMatiere = request.query_params.get('idMatiere')

        print('||||||||||||||||||||||||||||') 
        user = request.user
        try :
            if idPays:
              idPays = int(idPays)
            else:
              idPays = 0

            if idTypeEpreuve:
              idTypeEpreuve = int(idTypeEpreuve)
            else:
              idTypeEpreuve = 0

            if idEcole:
              idEcole = int(idEcole)
            else:
              idEcole = 0

            if idNiveau:
              idNiveau = int(idNiveau)
            else:
              idNiveau = 0

            if idMatiere:
              idMatiere = int(idMatiere)
            else:
              idMatiere = 0
            

            if idMatiere and annee and idNiveau and idTypeEpreuve and idPays: 
                # retourner les epreuves
                epreuves = Epreuve.objects.filter(Q(pays__id = idPays) & Q(type_epreuve_id = idTypeEpreuve) & Q(niveaux__id = idNiveau) & Q(annee_scolaire__contains = annee)  & Q(matieres__id = idMatiere)  & Q(actif = True))
            
                if (idEcole) :
                    epreuves = epreuves.filter(Q(ecole__id = idEcole)).prefetch_related('matieres', 'niveaux', 'type_epreuve', 'ecole')
                else :
                    epreuves = epreuves.prefetch_related('matieres', 'niveaux', 'type_epreuve')
                epreuvesSerializer = EpreuveSerializer(epreuves, many = True, context={"request": request})
                return Response({'epreuves' : epreuvesSerializer.data, 'idTypeEpreuve': idTypeEpreuve, 'idNiveau': idNiveau, 'idEcole': idEcole, 'idMatiere': idMatiere, 'annee': annee, 'idPays': idPays}, status = status.HTTP_200_OK)
            
            elif idMatiere and idNiveau and idTypeEpreuve and idPays : 
               # retouner les annees
                epreuves = Epreuve.objects.filter(Q(niveaux__id = idNiveau) & Q(type_epreuve_id = idTypeEpreuve) & Q(pays__id = idPays) & Q(matieres__id = idMatiere) & Q(actif = True))
                if (idEcole) :
                    epreuves = epreuves.filter(Q(ecole__id = idEcole))
                annees = []
                for epreuve in epreuves.all():
                    if epreuve.annee_scolaire and (not(epreuve.annee_scolaire in annees)):
                      annees.append(epreuve.annee_scolaire)
                return Response({'annees' : annees, 'idTypeEpreuve': idTypeEpreuve, 'idNiveau': idNiveau, 'idEcole': idEcole, 'idMatiere': idMatiere, 'idPays': idPays}, status = status.HTTP_200_OK)
                
            elif idNiveau and idTypeEpreuve and idPays: 
                print("ggggggggggggggggggggnnnnnnnnnnnnnnnnnnnnnnn")
                epreuves = Epreuve.objects.filter(Q(pays__id = idPays) & Q(type_epreuve_id = idTypeEpreuve) & Q(niveaux__id = idNiveau) & Q(actif = True))
                if (idEcole) :
                    epreuves = epreuves.filter(Q(ecole__id = idEcole))
                print(str(epreuves))
                matieres = [] 
                for epreuve in epreuves.all():
                      print(epreuve)
                      for matiere in epreuve.matieres.all():
                        if not(matiere.id in matieres):
                          matieres.append(matiere.id)
                matieres = Matiere.objects.filter(id__in = matieres).order_by('nom')
                matieresSerializer = MatiereSerializer(matieres, many = True)
                return Response({'matieres' : matieresSerializer.data, 'idTypeEpreuve': idTypeEpreuve, 'idNiveau': idNiveau, 'idEcole': idEcole, 'idPays': idPays}, status = status.HTTP_200_OK)
            
            elif idNiveau and idPays: 
                epreuves = Epreuve.objects.filter(Q(pays__id = idPays) & Q(niveaux__id = idNiveau) & Q(actif = True))
                if (idEcole) :
                    epreuves = epreuves.filter(Q(ecole__id = idEcole))
                types_epreuves = [] 
                for epreuve in epreuves :
                    if epreuve.type_epreuve and (not(epreuve.type_epreuve.id in types_epreuves)):
                      types_epreuves.append(epreuve.type_epreuve.id)
                types_epreuves = TypeEpreuve.objects.filter(id__in = types_epreuves)
                print(types_epreuves)
                typeEpreuveSerializer = TypeEpreuveSerializer(types_epreuves, many = True)
                return Response({'types_epreuves': typeEpreuveSerializer.data, 'idNiveau': idNiveau, 'idPays': idPays, 'idEcole': idEcole}, status = status.HTTP_200_OK)
            
            elif idTypeEpreuve and idPays :
                if (idEcole) :                  
                  epreuves = Epreuve.objects.filter(Q(ecole__id = idEcole) & Q(pays__id = idPays) & Q(actif = True))
                  print("ookkkkkkkkkkaaaaaaaaaaaaaaaayyyyyyyyyyyyyyyy")
                  print(str(epreuves))
                  niveaux = []
                  for epreuve in epreuves.all():
                      print(epreuve)
                      for niveau in epreuve.niveaux.all():
                        if not(niveau.id in niveaux):
                          niveaux.append(niveau.id)
                  print("ookkkkkkkkkkaaaaaaaaaaaaaaaayyyyyyyyyyyyyyyy")

                  if (user.eleve and user.eleve.niveau and (user.eleve.niveau in niveaux)) :
                      niveaux = Niveau.objects.filter(id__in = niveaux) 
                      niveauxSerializer = NiveauSerializer(niveaux, many = True)
                      return Response({'niveaux' : niveauxSerializer.data, 'idEcole': idEcole, 'idPays': idPays}, status = status.HTTP_200_OK)
                  
                  else :
                      niveaux = Niveau.objects.filter(id__in = niveaux) 
                      niveauxSerializer = NiveauSerializer(niveaux, many = True)
                      return Response({'niveaux' : niveauxSerializer.data, 'idEcole': idEcole, 'idPays': idPays}, status = status.HTTP_200_OK)
                else : 
                  typeEpreuve = TypeEpreuve.objects.get(id = idTypeEpreuve)
                  if(typeEpreuve.est_pour_eleves_dune_seule_ecole) :
                      ecoles = Ecole.objects.filter(Q(pays__id = idPays))
                      if (textEcole) and (textEcole.strip()) : 
                          ecoles = ecoles.filter(Q(nom__icontains = textEcole.strip()) | Q(aliases__icontains = textEcole.strip()))
                      ecoles = ecoles.prefetch_related('localite')
                      paginator = PageNumberPagination()
                      paginator.page_size = 50
                      ecoles = paginator.paginate_queryset(ecoles, request)
                      ecolesSerializer = EcoleSerializer(ecoles, many = True)
                      return paginator.get_paginated_response({'ecoles' : ecolesSerializer.data, 'idTypeEpreuve': idTypeEpreuve, 'textEcole': textEcole, 'idPays': idPays})
                  else:

                      typesEpreuvesFils = typeEpreuve.sous_types_epreuves.filter(Q(pays__id = idPays))
                      
                      if (len(typesEpreuvesFils) > 0):
                          if (textTypeEpreuve) and (textTypeEpreuve.strip()) : 
                              typesEpreuvesFils = typesEpreuvesFils.filter(Q(nom__icontains = textTypeEpreuve.strip()) | Q(aliases__icontains = textTypeEpreuve.strip()))
                        
                          paginator = PageNumberPagination()
                          paginator.page_size = 50
                          result_page = paginator.paginate_queryset(typesEpreuvesFils, request)
                          typeEpreuveSerializer = TypeEpreuveSerializer(result_page, many = True)
                          return paginator.get_paginated_response({'types_epreuves' : typeEpreuveSerializer.data, 'idTypeEpreuve': idTypeEpreuve, 'textTypeEpreuve': textTypeEpreuve, 'idPays': idPays})
                      else:
                          epreuves = Epreuve.objects.filter(Q(type_epreuve__id = idTypeEpreuve) & Q(pays__id = idPays) & Q(actif = True))
                          niveaux = []
                          for epreuve in epreuves.all():
                            niveaux = niveaux + list(epreuve.niveaux.values_list("id", flat=True))
                          niveaux = getListWithoutDuplicates(niveaux)   
                          """if (user.eleve and user.eleve.niveau and (user.eleve.niveau in niveaux)) :
                            niveaux = Ecole.objects.filter(Q(id__in = niveaux))
                            niveauxSerializer = NiveauSerializer(niveaux, many = True)
                            return Response({'idTypeEpreuve' : idTypeEpreuve, 'niveaux' : niveauxSerializer.data}, status = status.HTTP_200_OK)                
                          else : """
                          niveaux = Niveau.objects.filter(id__in = niveaux)
                          print(niveaux)
                          niveauxSerializer = NiveauSerializer(niveaux, many = True)
                          return Response({'idTypeEpreuve' : idTypeEpreuve, 'niveaux' : niveauxSerializer.data, 'idPays': idPays}, status = status.HTTP_200_OK)    
            
            elif idPays :
                print('@@@@@@@@@@@@@@@@@@@@@') 
                types_epreuves = TypeEpreuve.objects.filter(Q(pays__id = idPays) & Q(type_epreuve_parent = None))
                print(types_epreuves)
                typeEpreuveSerializer = TypeEpreuveSerializer(types_epreuves, many = True)
                print('okaaay')
                return Response({'types_epreuves': typeEpreuveSerializer.data, 'idPays': idPays}, status = status.HTTP_200_OK)
            else: 
                return Response('error' , status = status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print(str(e))
            return Response('error' , status = status.HTTP_400_BAD_REQUEST)
        

@permission_classes((AllowAny, ))
class LocaliteView(views.APIView):
    def get(self, request, format = None):
        print('&&&&&&&&&&&&&&&&&&&&&&&&&') 
        idLocalite = request.query_params.get('idLocalite')

        print('||||||||||||||||||||||||||||') 
        try :
            if idLocalite:
                idLocalite = int(idLocalite)
            
            if idLocalite:
                localite = Localite.objects.get(id=idLocalite)
            else:
                localite = None
            
            sousLocalites = Localite.objects.filter(localite_parente = localite).prefetch_related('sous_localites')
            sousLocalitesSerializer = LocaliteSerializer2(sousLocalites, many=True)
            return Response({"localites": sousLocalitesSerializer.data}, status=status.HTTP_200_OK)
    
        
        except Exception as e:
            print(str(e))
            return Response('error' , status = status.HTTP_400_BAD_REQUEST)
        

@permission_classes((AllowAny, ))
class TypeEpreuveView(views.APIView):
    def get(self, request, format = None):
        print('&&&&&&&&&&&&&&&&&&&&&&&&&') 
        idPays = request.query_params.get('idPays')
        idTypeEpreuve = request.query_params.get('idTypeEpreuve')
        textTypeEpreuve = request.query_params.get('textTypeEpreuve')

        print('||||||||||||||||||||||||||||') 
        try :
            if idPays:
              idPays = int(idPays)

            if idTypeEpreuve:
              idTypeEpreuve = int(idTypeEpreuve)
  
            if (idPays and idTypeEpreuve):
                pays = Pays.objects.get(id=idPays)
                typeEpreuve = TypeEpreuve.objects.get(id=idTypeEpreuve, pays=pays)
                sousTypesEpreuves = TypeEpreuve.objects.filter(type_epreuve_parent=typeEpreuve, pays=pays)

                if textTypeEpreuve:
                    sousTypesEpreuves = sousTypesEpreuves.filter(nom__icontains=textTypeEpreuve)
                paginator = PageNumberPagination()
                paginator.page_size = 10
                sousTypesEpreuves = paginator.paginate_queryset(sousTypesEpreuves, request)
                sousTypesEpreuvesSerializer = TypeEpreuveSerializer(sousTypesEpreuves, many=True)

                typeEpreuveSerializer = TypeEpreuveSerializer(typeEpreuve, many=False)
                return paginator.get_paginated_response({"typesEpreuves": sousTypesEpreuvesSerializer.data, "idTypeEpreuve": idTypeEpreuve,
                        "textTypeEpreuve": textTypeEpreuve, "typeEpreuveParent": typeEpreuveSerializer.data})
            
            elif idPays:
                pays = Pays.objects.get(id=idPays)
                sousTypesEpreuves = TypeEpreuve.objects.filter(type_epreuve_parent=None, pays=pays)

                if textTypeEpreuve:
                    sousTypesEpreuves = sousTypesEpreuves.filter(nom__icontains=textTypeEpreuve)
                paginator = PageNumberPagination()
                paginator.page_size = 10
                sousTypesEpreuves = paginator.paginate_queryset(sousTypesEpreuves, request)
                sousTypesEpreuvesSerializer = TypeEpreuveSerializer(sousTypesEpreuves, many=True)
                return paginator.get_paginated_response({"typesEpreuves": sousTypesEpreuvesSerializer.data,
                        "textTypeEpreuve": textTypeEpreuve, "typeEpreuveParent": None})
            else:
              return Response('error', status = status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            print(str(e))
            return Response('error' , status = status.HTTP_400_BAD_REQUEST)
        

@permission_classes((AllowAny, ))
class EcoleView(views.APIView):
    def get(self, request, format = None):
        print('&&&&&&&&&&&&&&&&&&&&&&&&&') 
        idPays = request.query_params.get('idPays')
        textEcole = request.query_params.get('textEcole')
        print('||||||||||||||||||||||||||||') 
        try :
            if idPays:
                idPays = int(idPays)

            if (idPays):
                pays = Pays.objects.get(id=idPays)
                ecoles = Ecole.objects.filter(pays=pays)

                if textEcole:
                    ecoles = ecoles.filter(nom__icontains=textEcole)
                ecoles = ecoles.prefetch_related('localite')
                paginator = PageNumberPagination()
                paginator.page_size = 10
                ecoles = paginator.paginate_queryset(ecoles, request)
                ecolesSerializer = EcoleSerializer(ecoles, many=True)
                return paginator.get_paginated_response({"ecoles": ecolesSerializer.data, "textEcole": textEcole})
            return Response('error', status = status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            print(str(e))
            return Response('error' , status = status.HTTP_400_BAD_REQUEST)
        
    def post(self, request, format=None):
        try:
          
          user = request.user
          if (user and user.id):
              newEcoleProposition = request.data.get('newEcoleProposition')    
              if (newEcoleProposition and newEcoleProposition.nom and newEcoleProposition.localite):
                localite = Localite.objects.get(id=newEcoleProposition.localite.id)
                localite_racine = None
                if (localite.localite_parente is None):
                    localite_racine = localite
                else:
                    localite_racine = localite.localite_parente
                
                while (localite_racine and localite_racine.localite_parente):
                    localite_racine = localite_racine.localite_parente

                pays = Pays.objects.get(localite=localite_racine)

                ecoleProposition = PropositionEcole.objects.create(
                    nom=newEcoleProposition.nom,
                    aliases=newEcoleProposition.aliases,
                    localite=localite,
                    pays=pays,
                    description=newEcoleProposition.description
                )

                user.eleve.new_ecole_proposition = ecoleProposition
                user.eleve.ecole = None
                user.eleve.save()
                userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                return Response({'user': userSerializer.data}, status=status.HTTP_201_CREATED)
          
          return Response('error', status = status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            print(str(e))
            return Response('error' , status = status.HTTP_400_BAD_REQUEST)



class GetAllVARSolutionsView(views.APIView):
    def get(self, request, format=None):
            user = request.user
            if (user and user.id):
              isLivre = request.query_params.get('isLivre')
              if isLivre == "True" or isLivre == "true":
                  isLivre = True
              else:
                  isLivre = False

              try:
                  paginator = None
                  varSolutions = VARSolution.objects.all().order_by('created_at')

                  if varSolutions:
                     if (isLivre):
                        varSolutions = varSolutions.filter((~Q(solution__partie = None) & ~Q(solution__partie__livre = None)))
                     else:
                        varSolutions = varSolutions.filter((~Q(solution__partie = None) & ~Q(solution__partie__epreuve = None)))

                     paginator = PageNumberPagination()
                     paginator.page_size = 7
                     result_page = paginator.paginate_queryset(varSolutions, request)
                     varSolutions = result_page
                     
                     idVars = []
                     for var in varSolutions:
                        idVars.append(var.solution.id)
                     
                     solutions = None
                     if (isLivre):
                        solutions = Solution.objects.filter(id__in = idVars).prefetch_related('partie', 'partie__livre'
                        , 'partie__livre__matieres', 'partie__livre__niveaux', 'utilisateur', 'utilisateur__eleve', 'utilisateur__eleve__niveau')
                     else:
                        solutions = Solution.objects.filter(id__in = idVars).prefetch_related('partie', 'partie__epreuve'
                        , 'partie__epreuve__type_epreuve', 'partie__epreuve__ecole'
                        , 'partie__epreuve__matieres', 'partie__epreuve__niveaux', 'utilisateur', 'utilisateur__eleve', 'utilisateur__eleve__niveau')
                     #print(solutions)
                     solutionsSerializer = SolutionSerializer3(solutions, many=True, context={"request": request})

                     return paginator.get_paginated_response({'solutions': solutionsSerializer.data})
                  else:
                     return Response('Not VAR solution found', status=status.HTTP_200_OK)
              except Exception as e:
                  print(str(e))
                  return Response('error', status=status.HTTP_400_BAD_REQUEST)
            return Response('error', status=status.HTTP_400_BAD_REQUEST)
    


class GetAutomatedShortListView(views.APIView):
    def get(self, request, format=None):
            fromLivres = request.query_params.get("fromLivres")
            fromEpreuves = request.query_params.get("fromEpreuves")

            try: 
              if (fromLivres =="True" or fromLivres == "true"):
                fromLivres = True
              else:
                fromLivres = False
              
              if (fromEpreuves == "True" or fromEpreuves == "true"):
                  fromEpreuves = True
              else:
                  fromEpreuves = False

              solutions = None
              row = None
              row = AutomatedShortList.objects.all()
              if (row and (len(row) > 0)):
                row = row[0] 
                if (fromLivres and row and row.livresShortList and ("new_solutions" in row.livresShortList)): 
                  print("new solutions short list") 
                  print(str(row.livresShortList["new_solutions"])) 
                  print(type(row.livresShortList["new_solutions"])) 
                  
                  solutions = Solution.objects.filter(id__in = row.livresShortList["new_solutions"]).prefetch_related('partie', 'partie__livre'
                        , 'partie__livre__matieres', 'partie__livre__niveaux', 'utilisateur', 'utilisateur__eleve', 'utilisateur__eleve__niveau')
            
                elif (fromEpreuves and row and row.epreuvesShortList and ("new_solutions" in row.epreuvesShortList)):
                  solutions = Solution.objects.filter(id__in = row.epreuvesShortList["new_solutions"]).prefetch_related('partie', 'partie__epreuve'
                        , 'partie__epreuve__type_epreuve', 'partie__epreuve__ecole'
                        , 'partie__epreuve__matieres', 'partie__epreuve__niveaux', 'utilisateur', 'utilisateur__eleve', 'utilisateur__eleve__niveau')

                #print(solutions)
                solutionsSerializer = SolutionSerializer3(solutions, many=True, context={"request": request})
                return Response ({'solutions': solutionsSerializer.data}, status = status.HTTP_200_OK)
              
              else:
                return Response('Not VAR Solution Short List found', status=status.HTTP_200_OK)
            except Exception as e:
              print(str(e))
              return Response('error', status=status.HTTP_400_BAD_REQUEST)
              


class RaccourciSolutionView(views.APIView):
    def get(self, request, format=None):
            user = request.user
            idSolution = request.query_params.get('idSolution')
            idChapitre = request.query_params.get('idChapitre')
            idExo = request.query_params.get('idExo')
            idLivre = request.query_params.get('idLivre')
            if (idSolution and idChapitre and idExo and idLivre and user and user.id):
              try:
                  idLivre = int(idLivre)
                  idChapitre = int(idChapitre)
                  idExo = int(idExo)
                  idSolution = int(idSolution)
                  
                  livres = Livre.objects.filter(id = idLivre).prefetch_related('branches', 'matieres', 'classes', 'niveaux', 'chapitres')
                  if (len(livres) != 1):
                     return Response('Not found ressources', status=status.HTTP_404_NOT_FOUND)
                  
                  
                  chapitres = None#chapitres = Chapitre.objects.filter(id = idChapitre)
                  if (not(chapitres) or (len(chapitres) != 1) or (chapitres[0].livre != livres[0].id)):
                     return Response('Not found ressources', status=status.HTTP_404_NOT_FOUND)
                  
                  exos = None#exos = Exo.objects.filter(id = idExo)
                  if (not(exos) or (len(exos) != 1) or (exos[0].chapitre != chapitres[0].id)):
                     return Response('Not found ressources', status=status.HTTP_404_NOT_FOUND)
                  
                  solutions = Solution.objects.filter(id = idSolution)
                  if (not(solutions) or (len(solutions) != 1) or (solutions[0].exo != exos[0].id)):
                     return Response('Not found ressources', status=status.HTTP_404_NOT_FOUND)
                  
                  photos = PhotoSolution.objects.filter(solution = solutions[0])
                  
                  psSerializer = PhotoSolutionSerializer(photos, many = True, context={"request": request})
                  livreSerializer = LivreSerializer(livres[0], many=False, context={"request": request})
                  chapitreSerializer = None#chapitreSerializer = ChapitreSerializer(chapitres[0], many=False)
                  exoSerializer = None#exoSerializer = ExoSerializer(exos[0], many=False)
                  solutionSerializer = SolutionSerializer2(solutions[0], many=False)

                  hasPostedSolution = False
                  currentUserSolution = Solution.objects.filter(exo = exos[0], utilisateur = user, indicatif__exact = user.indicatif)
                  if (currentUserSolution and (len(currentUserSolution) > 0)):
                     hasPostedSolution = True
                  
                  vote = Vote.objects.filter(utilisateur = user, solution = solutions[0]).last()
                  voteSerializer = VoteSerializer2(vote, many=False)

                  return Response({'livre': livreSerializer.data, 'chapitre': chapitreSerializer.data, 'exo': exoSerializer.data,
                                   'solution': solutionSerializer.data, 'photos': psSerializer.data, 
                                   'hasPostedSolution': hasPostedSolution, 'vote': voteSerializer.data}, status=status.HTTP_200_OK)
              except Exception as e:
                  print(str(e))
                  return Response('error', status=status.HTTP_400_BAD_REQUEST)
            return Response('error', status=status.HTTP_400_BAD_REQUEST)         
                

@permission_classes((AllowAny, ))
class StoresLinkView(views.APIView):
    def get(self, request, format=None):
        try:
            storeInfo = StoresLink.objects.all()
            storeInfo = storeInfo[0]
            storeInfo = StoresLinkSerializer(storeInfo, many=False).data
            return Response(storeInfo, status=HTTP_200_OK)
        except Exception as e:
            print(str(e))
            return Response('error', status=HTTP_400_BAD_REQUEST)
    

class ProfilView(views.APIView):
    def post(self, request, format=None):
        user = request.user
        if(user and user.id and user.statut):
            try:
                if (request.data.get('photo')):
                    user.photo = request.data.get('photo')
                    user.save()
                    userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                    return Response({'user': userSerializer.data}, status = status.HTTP_200_OK)
                elif (not(request.data.get('mode') is None)):
                    if request.data.get('mode') == True:
                       user.eleve.mode_discret = True
                    else:
                       user.eleve.mode_discret = False
                    user.eleve.save()
                    #print(request.data.get('mode'))
                    #print(user.eleve.mode_discret)
                    userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                    return Response({'user': userSerializer.data}, status = status.HTTP_200_OK)
                elif (not(request.data.get('est_disponible') is None)):
                    if request.data.get('est_disponible') == True:
                       user.professeur.est_disponible = True
                    else:
                       user.professeur.est_disponible = False
                    user.professeur.save()
                    userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                    return Response({'user': userSerializer.data}, status = status.HTTP_200_OK)
                elif (request.data.get('reputation_adjust') is not None ) and (request.data.get('motif') is not None) and (int(request.data.get('reputation_adjust')) in Solution.Retribution.values):
                    if (user.eleve):
                        user.eleve.reputation = user.eleve.reputation + int(request.data.get('reputation_adjust'))
                        retributions = user.eleve.retributions.split(";")
                        retributions.pop(0)
                        retributions.append(request.data.get('motif'))
                        user.eleve.retributions = ';'.join(retributions)
                        user.eleve.save()
                        userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                        return Response({'user': userSerializer.data}, status = status.HTTP_200_OK)
                elif (request.data.get('email') and request.data.get('resetPwd') and (request.data.get('email') == user.email)):
                    if user.statut and ((user.statut.rang == Statut.Rank.ELEVE) or (user.statut.rang == Statut.Rank.ETUDIANT) or (user.statut.rang == Statut.Rank.PROFESSEUR)):
                        user.set_password(request.data.get('resetPwd'))
                        user.save()
                        token = Token.objects.get(user = user)
                        token.delete()
                        token = Token.objects.create(user = user)
                        userSerializer = UtilisateurSerializer(token.user, context={"request": request})
                        return Response({'token': token.key, 'user': userSerializer.data}, status= status.HTTP_200_OK)
                elif (request.data.get('expoToken')):
                    user.expoNotifToken = request.data.get('expoToken')
                    user.save()
                    userSerializer = UtilisateurSerializer(user, context={"request": request})
                    return Response({'user': userSerializer.data}, status= status.HTTP_200_OK)
                elif (request.data.get('email') and request.data.get('lastPwd') and request.data.get('newPwd') and (request.data.get('email') == user.email)):
                    user = authenticate(email=request.data.get('email'), password=request.data.get('lastPwd'))
                    if not user:
                        return Response('error', status = status.HTTP_404_NOT_FOUND)
                    user.set_password(request.data.get('newPwd'))
                    user.save()
                    token = ""
                    try:
                      token = Token.objects.get(user = user)
                      token.delete()
                    except Exception as e:
                      print(str(e))
                    token = Token.objects.create(user = user)
                    userSerializer = UtilisateurSerializer(token.user, context={"request": request})
                    return Response({'token': token.key, 'user': userSerializer.data}, status= status.HTTP_200_OK)
                elif (request.data.get('principalesInfosUpdate')):
                  statut = Statut.objects.get(id = request.data.get('statut'))
                  if (statut.rang == Statut.Rank.ELEVE or statut.rang == Statut.Rank.ETUDIANT):
                        if (request.data.get('first_name') and request.data.get('last_name') and request.data.get('email') and request.data.get('tel') and request.data.get('indicatif')):
                          user.first_name = request.data.get('first_name').strip()
                          user.last_name = request.data.get('last_name').strip()
                          user.email = request.data.get('email').strip()
                          user.tel = request.data.get('tel').strip()

                          indicatif = request.data.get('indicatif')
                          if (indicatif and (indicatif.find('+') == -1)):
                              indicatif = '+' + indicatif.strip()
                          
                          user.indicatif = indicatif    
                          pays = Pays.objects.get(indicatif = indicatif)
                          user.pays = pays
                          
                          if (request.data.get('statut') != user.statut.id):
                            user.statut = statut

                          profil = None
                          if (user.eleve):
                            profil = user.eleve
                          else:
                            profil = ProfilEleve.objects.create()
                            user.eleve = profil
                            user.save()
                              
                          if (request.data.get('niveau')):
                            if (profil.niveau):
                                if (request.data.get('niveau') != profil.niveau.id):
                                  niveau = Niveau.objects.get(id = request.data.get('niveau'))
                                  profil.niveau = niveau
                            else:
                                niveau = Niveau.objects.get(id = request.data.get('niveau')) 
                                profil.niveau = niveau
                            profil.save()
                          
                          user.infos_basic_updated_at = timezone.now()
                          user.save()
                          userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                          return Response({'user': userSerializer.data}, status=status.HTTP_200_OK)
                    
                  elif (statut.rang == Statut.Rank.PROFESSEUR):
                    if (request.data.get('first_name') and request.data.get('last_name') and request.data.get('email') and request.data.get('tel') and request.data.get('indicatif')):  
                      user.email = request.data.get('email').strip()
                      user.tel = request.data.get('tel').strip()
                      
                      indicatif = request.data.get('indicatif')
                      if (indicatif and (indicatif.find('+') == -1)):
                        indicatif = '+' + indicatif.strip()
                          
                      user.indicatif = indicatif    
                      pays = Pays.objects.get(indicatif = indicatif)
                      user.pays = pays
                      
                      profil = None
                      if (user.professeur):
                        print('prof')
                        profil = user.professeur
                      else:
                        # Create a new ProfilProfesseur instance and save it
                        profil = ProfilProfesseur.objects.create()

                        user.professeur = profil  # Associate the new profile with the user
                        user.save()  # Persist the updated user instance
                        print('not prof')
                   
                      print(profil)
                      print(profil.id)
                       
                      if not(profil.est_identifie) or not(profil.prenom) or not(profil.nom):
                          user.first_name = request.data.get('first_name').strip()
                          user.last_name = request.data.get('last_name').strip()
                          profil.prenom = user.first_name
                          profil.nom = user.last_name

                      if (profil.verification_profil_terminee):
                        if (request.data.get('matieres_enseignees') and (len(request.data.get('matieres_enseignees')) > 0) 
                            and profil.matieres_enseignees and (len(profil.matieres_enseignees) > 0)):
                              diffMatieres = None
                              if(profil.matieres_enseignees[0].id):
                                diffMatieres = set(request.data.get('matieres_enseignees')) - set(profil.matieres_enseignees.values_list('id', flat=True))
                              else:
                                diffMatieres = set(request.data.get('matieres_enseignees')) - set(profil.matieres_enseignees)
                              
                              if diffMatieres and (len(diffMatieres) > 0):
                                # nouvelle matière à enseigner nécessitant verification
                                profil.verification_profil_terminee = False
                        elif (request.data.get('matieres_enseignees') and (len(request.data.get('matieres_enseignees')) > 0)):
                                # nouvelle matière à enseigner nécessitant verification
                                profil.verification_profil_terminee = False
                                     
                      
                      if (request.data.get('statut') != user.statut.id):
                          user.statut = statut
                              
                          
                      if (request.data.get('niveaux_enseignes')):
                          niveaux = Niveau.objects.filter(id__in=request.data.get('niveaux_enseignes'))

                          # Enregistrement de toute la hiérarchie des niveaux sélectionnés
                          niveaux_avec_parents = []
                          niveaux_uniques = []
                          if (niveaux):
                            for niveau in niveaux:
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
                            
                          profil.niveaux_enseignes.set(niveaux_uniques)  
                          
                      if (request.data.get('matieres_enseignees')):
                          matieres = Matiere.objects.filter(id__in=request.data.get('matieres_enseignees'))

                          profil.matieres_enseignees.set(matieres)
                            
                      profil.save()

                      user.infos_basic_updated_at = timezone.now()
                      user.save()
                      userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                      return Response({'user': userSerializer.data}, status=status.HTTP_200_OK)
                  else:
                        return Response('error', status = status.HTTP_400_BAD_REQUEST)
                else:
                    return Response('error', status = status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                print(str(e))
                return Response('error', status = status.HTTP_400_BAD_REQUEST)
        return Response('error', status = status.HTTP_400_BAD_REQUEST)
    
    def get(self, request, format=None):
      deletePhotoProfil = request.query_params.get('deletePhotoProfil')
      user = request.user
      if user and user.id:
          if (not(deletePhotoProfil is None)) and (deletePhotoProfil == "true"):
              user.photo = None
              user.save()
              userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
              return Response({'user': userSerializer.data}, status = status.HTTP_200_OK)
      return Response('error', status = status.HTTP_400_BAD_REQUEST)
    


class UserView(views.APIView):
    def delete(self, request, pk, format=None):
        user = request.user
        if user and user.id and pk and (user.id == int(pk)):
            try:
              solutions = Solution.objects.filter(utilisateur=user.id)
              for sol in solutions:
                sol.delete()

              dossiers = Dossier.objects.filter(utilisateur=user.id)
              for dos in dossiers:
                dos.delete()

              user.is_active = False
              user.save()
                 
              return Response('Compte désactivé et solutions supprimées!', status=status.HTTP_200_OK)
            except Exception as e:
              print(str(e))
              return Response('Erreur de désactivation compte ou suppression des solutions', status=status.HTTP_400_BAD_REQUEST)
        return Response('Erreur de désactivation compte ou suppression des solutions', status=status.HTTP_400_BAD_REQUEST)     
          


class VisitedExosView(views.APIView):
    def post(self, request, format=None):
        try:
            user = request.user
            ids = request.query_params.get('ids')
            
            if ((not(ids is None)) and user and user.id and user.pays):
              ids = json.loads(ids)
              parties = Partie.objects.filter(Q(id__in=ids))
              
              for partie in parties:
                if (partie.extra_data):
                  print("extra_data is here")
                  if (partie.extra_data["visiteurs"]):
                    print("visiteurs too")
                    visiteurs = partie.extra_data["visiteurs"]
                    index = -1
                    found = False
                    
                    for i in range(0, len(visiteurs)):
                      visite = visiteurs[i]
                      if (visite and (visite["idPays"] == user.pays.id)):
                        found = True
                        index = i
          
                    if ((index > -1) and found):
                      print("found")
                      visite = visiteurs[index]
                      if (visite["idVisiteurs"]):
                        if (not (user.id in visite["idVisiteurs"])):
                          visite["idVisiteurs"].pop(0)
                          visite["idVisiteurs"].append(user.id)
                          visite["nbVisiteurs"] = visite["nbVisiteurs"] + 1
                        else:
                          visite = {
                            "idPays": user.pays.id,
                            "idVisiteurs": ([0]*19) + [user.id],
                            "nbVisiteurs": 1
                          }
                    else:
                      print("not found")
                      visiteurs.append({
                        "idPays": user.pays.id,
                        "idVisiteurs": ([0]*19) + [user.id],
                        "nbVisiteurs": 1
                      })
                  else:
                    print("not visiteurs")
                    partie.extra_data["visiteurs"] = [{
                      "idPays": user.pays.id,
                      "idVisiteurs": ([0]*19) + [user.id],
                      "nbVisiteurs": 1
                    }]
                
                else:
                  print("not extra_data")
                  partie.extra_data = {
                     "visiteurs": [{
                        "idPays": user.pays.id,
                        "idVisiteurs": ([0]*19) + [user.id],
                        "nbVisiteurs": 1
                      }]
                    }
                
                partie.save()
                                         
            return Response('Visit saved', status=status.HTTP_201_CREATED)
        
        except Exception as e:
            print(str(e))
            return Response('Error', status=status.HTTP_400_BAD_REQUEST)

class VuesView(views.APIView):
    def post(self, request, format=None):
        idSolution = request.query_params.get('idSolution')
        user = request.user
        if(user and user.id and idSolution):
            idSolution = int(idSolution)
            solution = None
            try:
                solution = Solution.objects.get(id=idSolution)
                views = solution.vues.split(';')
                index = -1
                for i in range(0, len(views)):
                    if(views[i]):
                        indexTimer = views[i].find('|')
                        if(indexTimer != -1) and (int(views[i][0: indexTimer]) == user.id):
                            index = i
                            break
                if (index != -1):
                    return Response('Already exist', status = status.HTTP_200_OK)
                else:
                    solution.nb_vues = solution.nb_vues + 1
                    views.pop(0)
                    views.append(str(user.id) + '|' + str(timezone.now().timestamp()))
                    solution.vues = ';'.join(views)
                    solution.save()
                    return Response("View saved", status = status.HTTP_201_CREATED)
            except Exception as e:
                print(str(e))
                return Response("Error", status = status.HTTP_400_BAD_REQUEST)
        return Response("Error", status = status.HTTP_400_BAD_REQUEST)
    

class AlertView(views.APIView):
    def post(self, request, format=None):
        
        def update_reputation(solution, points):
          solution.utilisateur.eleve.reputation = solution.utilisateur.eleve.reputation  + points
          strPoints = ""
          if points > 0:
              strPoints = '+' + str(points)
          else:
              strPoints = str(points)
                  
          retributions = solution.utilisateur.eleve.retributions.split(';')
          retributions.pop(0)
          if(request.data.get('exo') and request.data.get('chapitre') and request.data.get('livre')):
              retributions.append(strPoints + " points, vous avez été signalé sur l'exo " 
              + str(request.data.get('exo')) + " - chapitre " + str(request.data.get('chapitre'))
              + " - livre " + str(request.data.get('livre')))
          else:
              retributions.append(strPoints + " points")
          solution.utilisateur.eleve.retributions = ';'.join(retributions)
          solution.utilisateur.eleve.save()

          #Nettoyage eventuel
          if solution.utilisateur.eleve.reputation < Solution.SEUIL_NETTOYAGE_TRACE:
              hisOtherSolutions = Solution.objects.filter(utilisateur = solution.utilisateur, active = True).all()
              for sol in hisOtherSolutions.all():
                 sol.active = False
                 sol.save()

        idSolution = request.query_params.get('idSolution')
        user = request.user
        if(user and user.id and idSolution):
            idSolution = int(idSolution)
            solution = None
            try:
                solution = Solution.objects.get(id=idSolution)
                alerts = solution.signalements.split(';')
                index = -1
                for i in range(0, len(alerts)):
                    if(alerts[i]):
                        indexTimer = alerts[i].find('|')
                        #print(indexTimer)
                        if(indexTimer != -1) and (int(alerts[i][0: indexTimer]) == user.id):
                            #print(alerts[i][0: indexTimer])
                            index = i
                            break
                if (index != -1):
                    return Response('Already exist', status = status.HTTP_200_OK)
                else:
                    solution.nb_signalements = solution.nb_signalements + 1
                    alerts.pop(0)
                    alerts.append(str(user.id) + '|' + str(timezone.now().date()))
                    solution.signalements = ';'.join(alerts)
                    if((not(solution.alerted_at)) and (solution.nb_signalements > Solution.SEUIL_SIGNALEMENT) and (solution.nb_vues > Solution.SEUIL_SIGNALEMENT) and ((solution.nb_signalements/solution.nb_vues) > Solution.TAUX_LIMITE_SIGNALEMENT)):
                        solution.active = False
                        solution.alerted_at = timezone.now() 
                        update_reputation(solution=solution, points=Solution.Retribution.SOLUTION_ALERTED)
                    solution.save()
                    return Response("Alert saved", status = status.HTTP_201_CREATED)
            except Exception as e:
                print(str(e))
                return Response("Error", status = status.HTTP_400_BAD_REQUEST)
        return Response("Error", status = status.HTTP_400_BAD_REQUEST)



@permission_classes((IsAuthenticatedOrReadOnly,))
class VoteView(views.APIView):

    def get(self, request, format=None):
      userId = request.query_params.get('userId')
      solutionIds = json.loads(request.query_params.get('solutionIds'))
      fromLivre = request.query_params.get('fromLivre')
      fromEpreuve = request.query_params.get('fromEpreuve')
      
      if userId and solutionIds and (len(solutionIds)>0) and (fromLivre or fromEpreuve):
          userId = int(userId)

          if fromLivre == "True" or fromLivre == "true":
              fromLivre = True
          else:
              fromLivre = False

          if fromEpreuve == "True" or fromEpreuve == "true":
              fromEpreuve = True
          else:
              fromEpreuve = False

          if (fromLivre or fromEpreuve):
              votes = Vote.objects.filter(utilisateur__id = userId, solution__id__in = solutionIds).order_by('-updated_at')
              if (votes):
                votesSerializer = VoteSerializer2(votes, many=True)
                votes = votesSerializer.data
              return Response(votes, status=status.HTTP_200_OK)
      return Response("Not vote found", status=status.HTTP_404_NOT_FOUND) 
    
    def get_object (self, pk):
       try:
          return Vote.objects.get(id = pk)
       except Vote.DoesNotExist:
          return None
    
    def put(self, request, format=None):
      user = request.user
      newVote = request.data["vote"]
      if (newVote and user and user.id and newVote['solution']):
        try:
          prevVote = Vote.objects.filter(utilisateur = user, solution = Solution.objects.get(id=newVote['solution'])).last()
          if ((newVote['carton'] == Vote.Carton.VERT) and (prevVote.carton == Vote.Carton.ROUGE)):
            prevVote.carton = newVote['carton']
            prevVote.solution.score = prevVote.solution.score + 2
            prevVote.solution.save()
            prevVote.save()
          elif ((newVote['carton'] == Vote.Carton.ROUGE) and (prevVote.carton == Vote.Carton.VERT)):
            prevVote.carton = newVote['carton']
            prevVote.solution.score = prevVote.solution.score - 2
            prevVote.solution.save()
            prevVote.save()
          elif (int(newVote['carton']) == 0):
            if (prevVote.carton == Vote.Carton.ROUGE):
              prevVote.solution.score = prevVote.solution.score + 1
              prevVote.solution.save()
              prevVote.delete()
            elif (prevVote.carton == Vote.Carton.VERT):
              prevVote.solution.score = prevVote.solution.score - 1
              prevVote.solution.save()
              prevVote.delete()
            else:
              return Response('error', status = status.HTTP_400_BAD_REQUEST)
          else:
            return Response('error', status = status.HTTP_400_BAD_REQUEST)
          return Response('Vote updated!', status = status.HTTP_201_CREATED)
        except Exception as e:
          print(str(e))
          return Response('error', status = status.HTTP_400_BAD_REQUEST)
      return Response('error', status = status.HTTP_400_BAD_REQUEST)
  
  
    def post(self, request, format = None):

      def give_bonus_pass_supporter(user, message):
        if (user.passPaid):
          user.passRenew = timezone.now()
        else:
          user.passPaid = True
          if (not(user.passSince)):
            user.passSince = timezone.now()
            user.passRenew = user.passSince
          else:
            user.passRenew = timezone.now()
        user.passTo = user.passRenew + timedelta(days=Pass.PASS_BAIL)
        user.save()

        retributions = user.eleve.retributions.split(';')
        retributions.pop(0)
        retributions.append(message + user.passTo.strftime("%Y-%m-%d"))
        user.eleve.retributions = ';'.join(retributions)
        user.eleve.save()

      def update_authorizations(reputation):
         for auth in reputation.eleve.authorizations.all():
            found = False
            if auth.id == reputation.matiere.id:
               found = True
            
            if found:
               if reputation.score <= Solution.SEUIL_AUTH_VOTE_MATIERE:
                  reputation.eleve.authorizations.delete(reputation.matiere)
            else:
               if reputation.score >= (-Solution.SEUIL_AUTH_VOTE_MATIERE):
                  reputation.eleve.authorizations.create(reputation.matiere)


      def update_reputation_matiere(solution, points):
         matieres = solution.exo.chapitre.livre.matieres.all()
         matiereReputations = Reputation.objects.filter(eleve = solution.utilisateur.eleve, matiere__id__in = matieres)
         for matiere in matieres:
            found = False
            for reputation in matiereReputations:
              if reputation.matiere.id == matiere.id:
                 found = True
                 reputation.score = reputation.score + points
                 reputation.save()
                 update_authorizations(reputation=reputation)
            if not found:
               update_authorizations(reputation=Reputation.objects.create(eleve = solution.utilisateur.eleve, matiere = matiere, score = points))


      def update_reputation(solution, points):
        solution.utilisateur.eleve.reputation = solution.utilisateur.eleve.reputation  + points
        strPoints = ""
        if points > 0:
            strPoints = '+' + str(points)
        else:
            strPoints = str(points)
                
        retributions = solution.utilisateur.eleve.retributions.split(';')
        retributions.pop(0)
        if(request.data.get('exo') and request.data.get('chapitre') and request.data.get('livre')):
            if points == Solution.Retribution.SOLUTION_CHAMPION:
              retributions.append(strPoints + " points, solution étoile sur l'exo " 
              + str(request.data.get('exo')) + " - chapitre " + str(request.data.get('chapitre'))
              + " - livre " + str(request.data.get('livre')))
            else: 
              retributions.append(strPoints + " points sur l'exo " 
              + str(request.data.get('exo')) + " - chapitre " + str(request.data.get('chapitre'))
              + " - livre " + str(request.data.get('livre')))
        else:
            retributions.append(strPoints + " points")
        solution.utilisateur.eleve.retributions = ';'.join(retributions)
        solution.utilisateur.eleve.save()

        #récompenses au posteur marquant beaucoup de points (200 de plus ou retribution de champion)
        if (points > 0) and ((points == Solution.Retribution.SOLUTION_CHAMPION) or (est_multiple_de_200(solution.utilisateur.eleve.reputation))):
          give_bonus_pass_supporter(user=solution.utilisateur, message="Pass Supporter " + solution.utilisateur.first_name + "! De par vos solutions de champion trés utiles, Ecolux vous récompense en rallongeant votre pass supporter jusqu'au ")
           

        #MAJ reputation matiere
        update_reputation_matiere(solution=solution, points=points)

        #Nettoyage eventuel
        if solution.utilisateur.eleve.reputation < Solution.SEUIL_NETTOYAGE_TRACE:
          hisOtherSolutions = Solution.objects.filter(utilisateur = solution.utilisateur, active = True)
          for sol in hisOtherSolutions.all():
            sol.active = False
            sol.save()


      def delete_votes(solution):
        votes = Vote.objects.filter(solution = solution)
        for vote in votes:
           #print(vote)
           vote.delete()

      newVote = request.data.get('vote')
      user = request.user
      if (newVote and newVote['carton'] and newVote['solution'] and user and user.id):
        try:
          vote = None

          solution = Solution.objects.get(id = newVote['solution'])
          if (newVote['carton'] == Vote.Carton.VERT):
            solution.score = solution.score + 1
          elif (newVote['carton'] == Vote.Carton.ROUGE):
            solution.score = solution.score - 1
          else:
            return Response('Error', status = status.HTTP_400_BAD_REQUEST)
          
          # MAJ reputation eleve
          if solution.carton == Solution.Carton.BLANCHE:
             if solution.score >= Solution.SEUIL_RETRIBUTION:
                solution.carton = Solution.Carton.VERT
                update_reputation(solution=solution, points=Solution.Retribution.SOLUTION_UP_VOTED)
             elif solution.score <= -Solution.SEUIL_RETRIBUTION:
                solution.carton = Solution.Carton.ROUGE
                update_reputation(solution=solution, points=Solution.Retribution.SOLUTION_DOWN_VOTED)
          elif solution.carton == Solution.Carton.VERT:
             if solution.score <= -Solution.SEUIL_RETRIBUTION:
                solution.carton = Solution.Carton.ROUGE
                update_reputation(solution=solution, points=Solution.Retribution.SOLUTION_DOWN_VOTED)
          elif solution.carton == Solution.Carton.ROUGE:
             if solution.score >= Solution.SEUIL_RETRIBUTION:
                solution.carton = Solution.Carton.VERT
                update_reputation(solution=solution, points=Solution.Retribution.SOLUTION_UP_VOTED)

          # DESACTIVATION solution
          if (solution.score < Solution.SEUIL_DESACTIVATION) and solution.active:
             solution.active = False
             #deleting previous votes to free space in database
             delete_votes(solution=solution)

          # MAXIMISATION votes de la solution
          if (solution.score >= Solution.SEUIL_VOTE) and (not(solution.champion)):
             solution.champion = True
             update_reputation(solution=solution, points=Solution.Retribution.SOLUTION_CHAMPION)
             #deleting previous votes to free space in database
             delete_votes(solution=solution)
             
          solution.save()
             
          vote = Vote.objects.create(carton = newVote['carton'], utilisateur = user, solution = solution)
          vote.save()

          # SAVE VOTES UTILES (PREMIERS VOTES)
          if ((solution.score >= -Solution.SEUIL_RETRIBUTION) and (solution.score <= Solution.SEUIL_RETRIBUTION)):
            user.eleve.nb_premiers_votes = user.eleve.nb_premiers_votes + 1
            user.eleve.save()

            # Bonus every 100 premiers votes
            if(est_multiple_de_100(user.eleve.nb_premiers_votes)):
              give_bonus_pass_supporter(user=user, message="Pass Supporter " + user.first_name + "! De par vos votes trés utiles de solutions sous-votées, Ecolux vous récompense en rallongeant votre pass supporter jusqu'au ")         

          return Response({"id": vote.id}, status = status.HTTP_201_CREATED)
        except Exception as e:
          print(str(e))
          return Response('Error', status = status.HTTP_400_BAD_REQUEST)
      return Response('Error', status = status.HTTP_400_BAD_REQUEST)


@permission_classes((AllowAny, ))
class PhotoSolutionView(views.APIView):
    def get(self, request, format=None):
      solutionId = request.query_params.get('solutionId')
      if solutionId:
        try:
          solutionId = int(solutionId)
          solution = Solution.objects.get(id = solutionId)
          photos = PhotoSolution.objects.filter(solution = solution)
          psSerializer = PhotoSolutionSerializer(photos, many=True, context={"request": request})
          return Response(psSerializer.data, status=status.HTTP_200_OK)
        except Exception as e:
          print(str(e))  
      return Response("Not photos found", status=status.HTTP_404_NOT_FOUND) 
    

class SolutionUploadView(views.APIView):
    def update_solutions_short_list(self, partie, solution):
        #print("999999999999999999999999999999999")
        try:
            row = AutomatedShortList.objects.all()
            if (row and (len(row) > 0)):
                row = row[0]
                if (partie and partie.livre):
                    #print("88888888888888888888888888888888")
                    #print(str(row))
                    #print(str(row.livresShortList))
                    if row.livresShortList and ("new_solutions" in row.livresShortList):
                      #print("777777777777777777777777777777")
                      if (len(row.livresShortList["new_solutions"]) > MAX_SHORT_LIST_SIZE):
                          row.livresShortList["new_solutions"] = row.livresShortList["new_solutions"][0:MAX_SHORT_LIST_SIZE]
                          for i in range(len(row.livresShortList["new_solutions"]) -2, -1, -1):
                            row.livresShortList["new_solutions"][i + 1] = row.livresShortList["new_solutions"][i] 
                          row.livresShortList["new_solutions"][0] = solution.id 

                      elif len(row.livresShortList["new_solutions"]) == MAX_SHORT_LIST_SIZE:
                          for i in range(len(row.livresShortList["new_solutions"]) -2, -1, -1):
                            row.livresShortList["new_solutions"][i + 1] = row.livresShortList["new_solutions"][i] 
                          row.livresShortList["new_solutions"][0] = solution.id 
                      else: 
                          row.livresShortList["new_solutions"] = [solution.id] + row.livresShortList["new_solutions"] 
                          #print("66666666666666666666666666666")
                    elif row.livresShortList and (not("new_solutions" in row.livresShortList)):
                      row.livresShortList["new_solutions"] = [solution.id]
                    elif not(row.livresShortList):
                      row.livresShortList = {"new_solutions": [solution.id]}

                elif (partie and partie.epreuve):
                  if row.epreuvesShortList and ("new_solutions" in row.epreuvesShortList):
                      if (len(row.epreuvesShortList["new_solutions"]) > MAX_SHORT_LIST_SIZE):
                          row.epreuvesShortList["new_solutions"] = row.epreuvesShortList["new_solutions"][0:MAX_SHORT_LIST_SIZE]
                          for i in range(len(row.epreuvesShortList["new_solutions"]) -2, -1, -1):
                            row.epreuvesShortList["new_solutions"][i + 1] = row.epreuvesShortList["new_solutions"][i] 
                          row.epreuvesShortList["new_solutions"][0] = solution.id 

                      elif len(row.epreuvesShortList["new_solutions"]) == MAX_SHORT_LIST_SIZE:
                          for i in range(len(row.epreuvesShortList["new_solutions"]) -2, -1, -1):
                            row.epreuvesShortList["new_solutions"][i + 1] = row.epreuvesShortList["new_solutions"][i] 
                          row.epreuvesShortList["new_solutions"][0] = solution.id 
                      else: 
                          row.epreuvesShortList["new_solutions"] = [solution.id] + row.epreuvesShortList["new_solutions"]
                  elif row.epreuvesShortList and (not("new_solutions" in row.epreuvesShortList)):
                      row.epreuvesShortList["new_solutions"] = [solution.id]
                  elif not(row.epreuvesShortList):
                    row.epreuvesShortList = {"new_solutions": [solution.id]}
                else:
                  #print("#####################")
                  print("Noooooo short list")
                
                row.save()
        except Exception as e:
            print(str(e))
            print('error updating solutions short list')
            
    def send_notification(self, partie, user):
      try:
        if (partie.livre):
            send_notif_to_someone(user=user, message="Hey " + user.first_name + ", tu es à la une des livres.")
        elif (partie.epreuve):
            send_notif_to_someone(user=user, message="Hey " + user.first_name + ", tu es à la une des épreuves.")      
      except Exception as e:
            print(str(e))
            print('error updating solutions short list')
    

    def post(self, request, format=None):
      camera = int(request.data.get('camera'))
      partieId = int(request.data.get('partieId'))
      user = request.user
      if camera and partieId and user and user.id:
        solution = None
        try:
          partie = Partie.objects.get(id = partieId)
          solution = Solution.objects.create(camera=camera, partie=partie, utilisateur=user, pays=user.pays)
          solution.save()

          if (user and user.eleve):
            user.eleve.nb_solutions = user.eleve.nb_solutions + 1
            user.eleve.last_solution_at = timezone.now()
            user.eleve.save()

          self.update_solutions_short_list(partie=partie, solution=solution)

          self.send_notification(partie=partie, user=user)

          return Response({"id": solution.id}, status=status.HTTP_201_CREATED)
        except Exception as e:
          print(str(e)) 
          if (solution):
             solution.delete()
      return Response("erreur", status=status.HTTP_400_BAD_REQUEST)

    def get_object (self, pk):
       try:
          return Solution.objects.get(id = pk)
       except Solution.DoesNotExist:
          return None

    def put(self, request, pk, format=None):
          solution = self.get_object(pk)
          photo = request.data.get("photo")
          numero = request.query_params.get("numero")
          disable = request.data.get("disable")
          if (photo):
            try:
              numero = int(numero)
              solution.photos.create(url=photo, numero=numero)
              return Response('Solution updated!', status=status.HTTP_201_CREATED)
            except Exception as e:
              print(str(e))
              solution.delete()
        
          elif disable:
            try:
              solution.active = False
              solution.save()
              return Response('Solution disabled!', status=status.HTTP_200_OK)
            except Exception as e:
              print(str(e))
              return Response('Erreur de désactivation de la solution', status=status.HTTP_400_BAD_REQUEST)
             
          return Response('Erreur de mise à jour de la solution', status=status.HTTP_400_BAD_REQUEST) 
    
    def delete(self, request, pk, format=None):
          solution = self.get_object(pk)
          try:
            solution.delete()
            return Response('Solution deleted!', status=status.HTTP_200_OK)
          except Exception as e:
            print(str(e))
            return Response('Erreur de suppression de la solution', status=status.HTTP_400_BAD_REQUEST) 
          


class DossierView(views.APIView):
    def get(self, request, format=None):
        user = request.user
        if(user and user.id):
            try:
                dossiers = None
                if((user.statut.rang == Statut.Rank.ELEVE) or (user.statut.rang == Statut.Rank.ETUDIANT)):
                    dossiers = Dossier.objects.filter(utilisateur=user, statut__id=user.statut.id)
                
                dossiersSerializer = DossierSerializer(dossiers, many=True)
                return Response(dossiersSerializer.data, status = status.HTTP_200_OK)
            except Exception as e:
                print(str(e)) 
                return Response('error', status = status.HTTP_400_BAD_REQUEST)
        return Response('error', status = status.HTTP_400_BAD_REQUEST)

class DossierUploadView(views.APIView):
    def post(self, request, format=None):
        camera = int(request.data.get('camera'))
        user = request.user
        if camera and user and user.id:
            try:
                dossier = None
                textToSet = ''
                if ((user.statut.rang == Statut.Rank.ELEVE) or (user.statut.rang == Statut.Rank.ETUDIANT)):
                    priorAuthorizations = user.eleve.authorizations.all()
                    if (priorAuthorizations and (len(priorAuthorizations)>0)):
                        authorization = None
                        for authorization in priorAuthorizations:
                            textToSet = textToSet + authorization.nom + ', '
                        if (textToSet):
                            textToSet = textToSet[0:len(textToSet) - len(', ')]
                statut = Statut.objects.get(id=user.statut.id)
                dossier = Dossier.objects.create(camera=camera, utilisateur=user, statut=statut, prior_authorizations=textToSet)
                dossier.save()
                return Response({'id': dossier.id}, status= status.HTTP_201_CREATED)
            except Exception as e:
                print(str(e))
                if(dossier):
                    dossier.delete()
        return Response('Erreur', status = status.HTTP_400_BAD_REQUEST)
        
        
    def get_object(self, pk):
        try:
            return Dossier.objects.get(id=pk)
        except Dossier.DoesNotExist:
            return None
            
    def put(self, request, pk, format=None):
        dossier = self.get_object(pk)
        photo = request.data.get('photo')
        numero = request.query_params.get('numero')
        if (photo):
            try:
                numero = int(numero)
                dossier.photos.create(url=photo, numero=numero)
                return Response('Dossier updated!', status = status.HTTP_201_CREATED)
            except Exception as e:
                print(str(e))
                dossier.delete()
        return Response('Erreur de mise à jour du dossier', status = status.HTTP_400_BAD_REQUEST)
        
    def delete(self, request, pk, format=None):
        dossier = self.get_object(pk)
        try:
            dossier.delete()
            return Response('Dossier deleted!', status = status.HTTP_200_OK)
        except Exception as e:
            print(str(e))
            return Response('Erreur de suppression du dossier', status = status.HTTP_400_BAD_REQUEST)
  


class BookView(views.APIView):
    def post(self, request, format=None):
        serializer = LivreSerializer2(data=request.data)
        if serializer.is_valid():
          livre = None
          try:
            livre = serializer.save()

            nbExosByChapitre = request.data.get('nbExosByChapitreBrut')
            matiere = request.data.get('matiereBrut')
            classe = request.data.get('classeBrut')
            branches = request.data.get('branchesBrut')
            indicatif = request.data.get('indicatifPays')

   
            if (indicatif and (indicatif.find('+') == -1)):
                indicatif = '+' + indicatif.strip()

            livre.pays.add(Pays.objects.get(indicatif__exact = indicatif))

            livre.matieres.add(Matiere.objects.get(id=matiere["id"]))
      
            classe=None#classe = Classe.objects.get(id=classe["id"])
            livre.classes.add(classe)
            livre.niveaux.add(classe.niveau)

            branchesId = []
            for branche in branches:
              branchesId.append(branche["id"])
            b=None#b = Branche.objects.filter(id__in=branchesId)
            livre.branches.add(*(b))
            
            for numChap in range(1, int(request.data.get('nbre_chapitres')) + 1):
              livre.chapitres.create(numero=numChap, nbre_exos=nbExosByChapitre[numChap -1])

            for chapitre in livre.chapitres.all():
              for numExo in range(1, chapitre.nbre_exos + 1):
                chapitre.exos.create(numero=numExo)
            
            user = request.user
            if (user and user.id):
              livre.utilisateur = user
              livre.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
          except Exception as e:
              print(str(e))
              if(livre):
                livre.delete()
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get_object (self, pk):
       try:
          return Livre.objects.get(id = pk)
       except Livre.DoesNotExist:
          return None
       
    def put(self, request, pk, format=None):
          livre = self.get_object(pk)
          couverture = request.data["couverture"]
          if(couverture):
            try:
              livre.couverture = couverture
              livre.save()
              return Response('Couverture updated!', status=status.HTTP_201_CREATED)
            except Exception as e:
              print(str(e))
              livre.couverture = None
              livre.save()
          return Response('Erreur de mise à jour de la couverture', status=status.HTTP_400_BAD_REQUEST)



class BookPropositionView(views.APIView):
    def post(self, request, format=None):
      serializer = PropositionLivreSerializer(data=request.data)
      if serializer.is_valid():
          proposition = None
          try:
              proposition = serializer.save()
              niveaux_ids_selected = request.data.get('niveaux_ids_selected')
              matieres_ids_selected = request.data.get('matieres_ids_selected')
              composition = request.data.get('composition')
              
              niveaux = Niveau.objects.filter(id__in=niveaux_ids_selected)
              matieres = Matiere.objects.filter(id__in=matieres_ids_selected)

              # Enregistrement de toute la hiérarchie des niveaux sélectionnés
              niveaux_avec_parents = []
              niveaux_uniques = []
              if (niveaux):
                for niveau in niveaux:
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
              
              proposition.niveaux.add(*niveaux_uniques)
              proposition.matieres.add(*matieres)
              
              proposition.composition = composition
              
              user = request.user
              
              if (user and user.id):
                proposition.utilisateur = user
                proposition.pays.add(user.pays)
                proposition.save()
              
              return Response(serializer.data, status=status.HTTP_201_CREATED)
          except Exception as e:
              print(str(e))
              if(proposition):
                  proposition.delete()
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get_object (self, pk):
      try:
        print(pk)
        return PropositionLivre.objects.get(id=pk)
      except PropositionLivre.DoesNotExist:
        return None
      

    def put(self, request, pk, format=None):
      print('Enter')
      print(pk)
      proposition = self.get_object(pk)
      print(proposition)
      print('Okay')
      couverture = request.data["couverture"]
      print('Okaysssssss')
      if(couverture):
        try:
          print('Okayssssssssssffffffffff')
          proposition.couverture = couverture
          proposition.save()
          return Response('Couverture updated!', status=status.HTTP_201_CREATED)
        except Exception as e:
          print(str(e))
          proposition.couverture = None
          proposition.save()
      return Response('Erreur de mise à jour de la couverture', status=status.HTTP_400_BAD_REQUEST)


@permission_classes ((AllowAny,))
class GetAllNiveauxAndMatieres(views.APIView):
    def get(self, request, format=None):
      data = None
      pays = request.query_params.get('pays')
      niveau = request.query_params.get('niveau')
      try:
        if pays is not None:
          pays = int(pays)
        
        if niveau is not None:
          niveau = int(niveau)

        if niveau and pays:
          niveau = Niveau.objects.get(id=niveau)
          pays = Pays.objects.get(id=pays)
          #print('####################')
          niveauxIds = []
          # Get Final Parent
          #print(niveau)
          #print(niveau.niveau_parent)
          #print(niveau.pays)
          while niveau.niveau_parent:
            #print('@@@@@@@@@@@@@@@@@@@@@@')
            niveauxIds.append(niveau.id)
            niveau = niveau.niveau_parent
          niveauxIds.append(niveau.id)
          #print(niveau)
          # Get All the niveau Tree From Up to Down
          niveauSerializer = NiveauSerializerTreeUpDown(niveau, many=False, context={'indicatif': pays.indicatif}).data
          #print(niveauSerializer)
          #print(niveauxIds)
          matieres = Matiere.objects.filter(niveaux__id__in=niveauxIds).distinct().order_by('rang')
          #print(matieres)
          matieresSerializers = MatiereSerializer2(matieres, many=True).data
          data = {'niveau': niveauSerializer, 'matieres': matieresSerializers}

          return Response(data)

        else:
            return Response('error', status=status.HTTP_400_BAD_REQUEST)

      except Exception as e:
          print(str(e))
          return Response('error', status=status.HTTP_400_BAD_REQUEST)




class EpreuvePropositionView(views.APIView):
    def post(self, request, format=None):
        try:
          titre = request.data.get('titre')
          nbPage = request.data.get('nbPage')
          typeEpreuve = request.data.get('typeEpreuve')
          numero = request.data.get('numero')
          anneeScolaire = request.data.get('anneeScolaire')
          ecole = request.data.get('ecole')
          matieresIdsSelected = request.data.get('matieresIdsSelected')
          niveauxIdsSelected = request.data.get('niveauxIdsSelected')
          camera = request.data.get('camera')
          
          user = request.user
          proposition = PropositionEpreuve.objects.create(
              titre=titre, numero=numero,
              annee_scolaire=anneeScolaire,
              utilisateur=user, nbre_pages=nbPage
          )

          niveaux = Niveau.objects.filter(id__in=niveauxIdsSelected)
          matieres = Matiere.objects.filter(id__in=matieresIdsSelected)

          # Enregistrement de toute la hiérarchie des niveaux sélectionnés
          niveaux_uniques = []
          if (niveaux):
            for niveau in niveaux:
              found = False
              for niv in niveaux_uniques:
                if niv.id == niveau.id:
                  found = True
                  break
              if not found:
                niveaux_uniques.append(niveau)
              
          proposition.niveaux.add(*niveaux_uniques)
          proposition.matieres.add(*matieres)
              
          proposition.pays.add(user.pays)


          print("uuuuuuuuuuuuuuuuuiiiiiiiiiiiiiiiiiiiiiiiiiii")
          print("1")
          # définition école et type épreuve
          if(ecole and ('id' in ecole) and ecole["id"]):
              print("0")
              ecole = Ecole.objects.get(id=ecole["id"])
              print("a")
              proposition.ecole = ecole
              print("b")
          elif(ecole and ('nom' in ecole) and ('localite' in ecole)):
              localite = Localite.objects.get(id=ecole["localite"]["id"])
              print("c")
              localite_racine = None
              if(localite.localite_parente is None):
                  localite_racine = localite
              else:
                  localite_racine = localite.localite_parente
              print("d")
              while (localite_racine and localite_racine.localite_parente):
                  localite_racine = localite_racine.localite_parente

              print("e")
              aliases = None
              if ('aliases' in ecole):
                  aliases = ecole["aliases"]

              description = None
              if ('description' in ecole):
                  description = ecole["description"]
              
              ecoleProposition = PropositionEcole.objects.create(
                  nom=ecole["nom"],
                  aliases=aliases,
                  localite=localite,
                  pays=localite_racine.pays,
                  description=description
              )
              print("f")

              proposition.new_ecole_proposition = ecoleProposition

          print("oooooooooooooooooooooaaaaaaaaaaaaaaaaaaaaaaaa")
          
          print(typeEpreuve)
          print(type(typeEpreuve))
          if (typeEpreuve and ('id' in typeEpreuve) and typeEpreuve["id"]):
              print("a")
              typeEpreuve = TypeEpreuve.objects.get(id=typeEpreuve["id"])
              proposition.type_epreuve = typeEpreuve

          elif (typeEpreuve and ('nom' in typeEpreuve)):
              print("f")
              typeEpreuveParent=None
              print(typeEpreuveParent)
              if (('typeEpreuveParent' in typeEpreuve) and typeEpreuve["typeEpreuveParent"] and ('id' in typeEpreuve["typeEpreuveParent"])):
                  typeEpreuveParent = TypeEpreuve.objects.get(id=typeEpreuve["typeEpreuveParent"]["id"])
              print(type(typeEpreuveParent))

              aliases = None
              if ('aliases' in typeEpreuve):
                  aliases = typeEpreuve["aliases"]

              description = None
              if ('description' in typeEpreuve):
                  description = typeEpreuve["description"]

              typeEpreuveProposition = PropositionTypeEpreuve.objects.create(
                  nom=typeEpreuve["nom"],
                  aliases=aliases,
                  description=description,
                  type_epreuve_parent=typeEpreuveParent
              )
              print("c")

              typeEpreuveProposition.pays.add(user.pays)
              typeEpreuveProposition.save()
              proposition.new_type_epreuve_proposition = typeEpreuveProposition

          print("uuuuuuuuuuuuuuuuuuuunnnnnnnnnnnnnnnnnnnnnnnnnnnnnn")

          proposition.save()

          return Response({'id': proposition.id}, status=status.HTTP_201_CREATED)
        
        except Exception as e:
          print(str(e))
          if (proposition):
              proposition.delete()
          return Response('error', status=status.HTTP_400_BAD_REQUEST)

    
    def get_object(self, pk):
        try:
          print(pk)
          return PropositionEpreuve.objects.get(id=pk)
        except PropositionEpreuve.DoesNotExist:
          return None
        
        
    def put(self, request, pk, format=None):
        proposition_epreuve = self.get_object(pk)
        image = request.data.get('image')
        pdf = request.data.get('pdf')
        numero = request.query_params.get('numero')
        composition = request.data.get('composition')
        phone_number_author = request.data.get('phone_number_author')

        print("oookkkkkkkaaaaaaaaaaaayyyyyyyyy")

        if (image):
            try:
              numero = int(numero)
              Document.objects.create(image=image, numero=numero, proposition_epreuve=proposition_epreuve)
              return Response('image epreuve updated!', status=status.HTTP_201_CREATED)
            except Exception as e:
              print(str(e))
              proposition_epreuve.delete()
              return Response('Erreur upload photos epreuve', status=status.HTTP_400_BAD_REQUEST)
            
        elif (pdf):
            print("oookkkkkkkaaaaaaaaaaaayyyyyyyyy")
            try:
              numero = int(numero)
              Document.objects.create(pdf=pdf, numero=numero, proposition_epreuve=proposition_epreuve)
              return Response('pdf epreuve updated!', status=status.HTTP_201_CREATED)
            except Exception as e:
              print(str(e))
              proposition_epreuve.delete()
              return Response('Erreur upload pdf epreuve', status=status.HTTP_400_BAD_REQUEST)
            
        elif (composition):
            try:
              proposition_epreuve.composition = composition
              proposition_epreuve.phone_number_author = phone_number_author
              proposition_epreuve.save()
              return Response("définition de la hiérarchie de l'épreuve", status=status.HTTP_201_CREATED)
            except Exception as e:
                print(str(e))
                return Response("Erreur de définition de la hiérarchie de l'épreuve")
            
        return Response('Erreur update epreuve', status=status.HTTP_400_BAD_REQUEST)
            
    
    def delete(self, request, pk, format=None):
        proposition_epreuve = self.get_object(pk)
        try:
            proposition_epreuve.delete()
            return Response('Epreuve deleted!', status = status.HTTP_200_OK)
        except Exception as e:
            print(str(e))
            return Response("Erreur de suppression de l'épreuve", status = status.HTTP_400_BAD_REQUEST)



class GetSolutions(views.APIView):
    def get(self, request, format=None):
        
        try:
            idPartie = request.query_params.get('partie')
            idPays = request.query_params.get('pays')
            fromLivre = request.query_params.get('fromLivre')
            fromEpreuve = request.query_params.get('fromEpreuve')
            orderingStrategy = request.query_params.get('orderingStrategy')
            user = request.user

            if ((not (idPartie is None)) and (not (idPays is None)) and (not (orderingStrategy is None)) and (fromLivre or fromEpreuve) and (user and user.id)):
                idPartie = int(idPartie)
                idPays = int(idPays)
                orderingStrategy = int(orderingStrategy)

                if fromLivre == "True" or fromLivre == "true":
                    fromLivre = True
                else:
                    fromLivre = False

                if fromEpreuve == "True" or fromEpreuve == "true":
                    fromEpreuve = True
                else:
                    fromEpreuve = False

                
                solutions = None
                currentUserSolution = None
                if fromLivre or fromEpreuve:
                  partie = Partie.objects.get(id = idPartie)
                  if (partie):

                    userSerializer = UtilisateurSerializer(user, context={"request": request})
                    
                    partieSerializer = PartieSerializer(partie, many=False, context={"request": request})

                    currentUserSolution = Solution.objects.filter(partie=partie, utilisateur=user).select_related("utilisateur")
                    if currentUserSolution:
                      currentUserSolution = currentUserSolution[0]
                      CUSSerializer = SolutionSerializer2(currentUserSolution, many=False, context={"request": request})
                      currentUserSolution = CUSSerializer.data

                    pays = Pays.objects.get(id=idPays)
          
                    solutions = None
                    if orderingStrategy == Solution.OrderingStrategy.RECENCE:
                        solutions = Solution.objects.filter(Q(partie=partie) & Q(active=True) & Q(pays=pays)).order_by("-created_at").select_related("utilisateur")
                    elif orderingStrategy == Solution.OrderingStrategy.NB_VOTE:
                        solutions = Solution.objects.filter(Q(partie=partie) & Q(active=True) & Q(pays=pays)).order_by("-score", "-utilisateur__eleve__moyenne_ecole_sur_20").select_related("utilisateur")
                    elif orderingStrategy == Solution.OrderingStrategy.REPUTATION:
                        solutions = Solution.objects.filter(Q(partie=partie) & Q(active=True) & Q(pays=pays)).order_by("-utilisateur__eleve__reputation", "-utilisateur__eleve__moyenne_ecole_sur_20").select_related("utilisateur")
                    elif orderingStrategy == Solution.OrderingStrategy.HASARD:
                        solutions = Solution.objects.filter(Q(partie=partie) & Q(active=True) & Q(pays=pays)).order_by("?").select_related("utilisateur")


                    nbSolutions = 0
                    paginator = None
                    if (solutions and (len(solutions)>0)):
                      nbSolutions = solutions.count()
                      paginator = PageNumberPagination()
                      paginator.page_size = 7
                      result_page = paginator.paginate_queryset(solutions, request)
                      solutions = result_page
                      solutionSerializer = SolutionSerializer2(solutions, many=True, context={"request": request}) 
                      solutions = solutionSerializer.data
                      
                      data = {'partie': partieSerializer.data, 'solutions': solutions, 'nbSolutions': nbSolutions, 'maxSolutions': Solution.MAX_SOLUTION, 'currentUserSolution': currentUserSolution, 'user': userSerializer.data, 'APP_VERSION_IN_STORE': APP_VERSION_IN_STORE}

                      return paginator.get_paginated_response(data)
                    else:                   
                      
                      celebrity = select_random_celebrity(Celebrity.Usage.POST_SOLUTION)
                      celebritySerializer = CelebritySerializer(celebrity, many=False, context={'request': request})
                      
                      data = {'results': {'celebrity': celebritySerializer.data, 'partie': partieSerializer.data, 'solutions': solutions, 'nbSolutions': nbSolutions, 'maxSolutions': Solution.MAX_SOLUTION, 'currentUserSolution': currentUserSolution, 'user': userSerializer.data, 'APP_VERSION_IN_STORE': APP_VERSION_IN_STORE}}
                      
                      return Response(data, status = HTTP_200_OK)       
                  
            return Response('Not Found Exo', status = HTTP_404_NOT_FOUND)
        except Exception as e:
            print(str(e))
            return Response('Not Found Exo', status = HTTP_404_NOT_FOUND)
        
   


@permission_classes((AllowAny, ))
class GetBookWithRelatives(views.APIView):
    def get_object (self, pk):
       try:
          return Livre.objects.prefetch_related('matieres', 'niveaux').get(id = pk)
       except Livre.DoesNotExist:
          return None
       
    def  get(self, request, pk, format=None):
        livre = self.get_object(pk=pk)
        if (livre):
          livreSerializer = LivreSerializer(livre, many=False, context={"request": request})
          return Response(livreSerializer.data)
        return Response('Not Found Book', status = HTTP_404_NOT_FOUND)
        


@permission_classes ((AllowAny,))
class GetAllBooksWithRelatives(views.APIView):
  def get (self, request, format = None):
    try:
      matieres = request.query_params.get('matieres')
      nbPage = request.query_params.get('nbPage')
      nbChapitre = request.query_params.get('nbChapitre')

      search = request.query_params.get('search')
      niveaux = request.query_params.get('niveaux')
      actif = request.query_params.get('actif')
      ids = request.query_params.get('ids')
      pays = request.query_params.get('pays')
      
      if actif and actif.strip():
        if actif.strip().lower() == "true":
          actif = True
        elif actif.strip().lower() == "false":
          actif = False
        elif actif.strip().lower() == "all":
          pass
        else:
          actif = None
      else:
        actif = None

      if pays:
        pays = int(pays)
      
      if niveaux:
        niveaux = json.loads(niveaux)

      if matieres:
        matieres = json.loads(matieres)

      if nbPage:
        nbPage = int(nbPage)

      if nbChapitre:
        nbChapitre = int(nbChapitre)

      livres = None
      if (not (actif is None)) and pays:
        if (not (ids is None)):
          ids = json.loads(ids)
          if len(ids) != 0:
            livres = Livre.objects.filter(Q(actif=actif) & Q(id__in=ids) & Q(pays__id=pays)).prefetch_related('matieres', 'niveaux')
          else:
            livres = Livre.objects.filter(Q(actif=actif) & Q(pays__id=pays)).prefetch_related('matieres', 'niveaux')
        elif (not (search is None)):
          if (search.strip() != ''):
            livres = Livre.objects.filter(Q(actif=actif) & (Q(nom__icontains=search.strip()) | Q(aliases__icontains=search.strip()))
            & Q(pays__id=pays)).prefetch_related('matieres', 'niveaux')
          else:
            livres = Livre.objects.filter(Q(actif=actif) & Q(pays__id=pays)).prefetch_related('matieres', 'niveaux')
        elif (not (niveaux is None)):
          if((not(matieres is None)) and (not(nbPage is None)) and (not(nbChapitre is None))):
              livres = Livre.objects.filter( 
                                            Q(nbre_pages__range=(int(nbPage) -10, int(nbPage) +10)) 
                                            & Q(nbre_chapitres__range=(int(nbChapitre) -1, int(nbChapitre) +1)) 
                                            & Q(matieres__id__in = matieres)
                                            & Q(niveaux__id__in = niveaux)
                                            & Q(pays__id=pays)
                          ).prefetch_related('matieres','niveaux')
          else:
              livres = Livre.objects.filter(Q(actif=actif) & Q(niveaux__id__in = niveaux) & Q(pays__id=pays)).prefetch_related('matieres','niveaux')
        else:
          livres = Livre.objects.filter(Q(actif=actif) & Q(pays__id=pays)).prefetch_related('matieres', 'niveaux')
  
        

      paginator = PageNumberPagination()
      paginator.page_size = 10
      livres = paginator.paginate_queryset(livres, request)
      niveaux=[]
      matieres=[]
      for livre in livres:
        for matiere in livre.matieres.all():
          matieres.append(matiere)
        for niveau in livre.niveaux.all():
          niveaux.append(niveau)

      niveauxSerializer = NiveauSerializerTreeDownUp(niveaux, many =True)
      matieresSerializer = MatiereSerializer(matieres, many=True)
  
      niveaux = getListWithoutDuplicatedObject(niveauxSerializer.data)
      matieres = getListWithoutDuplicatedObject(matieresSerializer.data)

      livresSerializer = LivreSerializer2(livres, many=True, context={"request": request})
      livres = livresSerializer.data

      ecoluxCompany = EcoluxCompany.objects.all()
      if ecoluxCompany and (len(ecoluxCompany) > 0):
        ecoluxCompany = ecoluxCompany[0]
      ecoluxCompanySerializer = EcoluxCompanySerializer(ecoluxCompany, many=False)

      celebrity = select_random_celebrity(Celebrity.Usage.BUY_SOMETHING)
      celebritySerializer = CelebritySerializer(celebrity, many=False, context={'request': request})
      
      data = {'livres': livres, 'matieres': matieres, 'niveaux': niveaux, 'ecoluxCompany': ecoluxCompanySerializer.data, 'celebrity': celebritySerializer.data}  
      return paginator.get_paginated_response(data) 
    except Exception as e:
        print(str(e))
        return Response('error', status=status.HTTP_400_BAD_REQUEST)
    

    
@permission_classes ((AllowAny,))
class GetAllBookPropositionsWithRelatives(views.APIView):
  def get (self, request, format = None):
    try:
      matieres = request.query_params.get('matieres')
      nbPage = request.query_params.get('nbPage')
      nbChapitre = request.query_params.get('nbChapitre')

      search = request.query_params.get('search')
      niveaux = request.query_params.get('niveaux')
      ids = request.query_params.get('ids')
      pays = request.query_params.get('pays')
      

      if pays:
        pays = int(pays)
      
      if niveaux:
        niveaux = json.loads(niveaux)

      if matieres:
        matieres = json.loads(matieres)

      if nbPage:
        nbPage = int(nbPage)

      if nbChapitre:
        nbChapitre = int(nbChapitre)

      propositions = None
      if pays:
        if (not (ids is None)):
            ids = json.loads(ids)
            if len(ids) != 0:
              propositions = PropositionLivre.objects.filter(Q(id__in=ids) & Q(pays__id=pays) & ~Q(etat=PropositionLivre.Etat.PROBLEME_EXECUTION)).prefetch_related('matieres', 'niveaux')
            else:
              propositions = PropositionLivre.objects.filter(Q(pays__id=pays) & ~Q(etat=PropositionLivre.Etat.PROBLEME_EXECUTION)).prefetch_related('matieres', 'niveaux')
        elif (not (search is None)):
            if (search.strip() != ''):
              propositions = PropositionLivre.objects.filter((Q(nom__icontains=search.strip()) | Q(aliases__icontains=search.strip()))
              & Q(pays__id=pays) & ~Q(etat=PropositionLivre.Etat.PROBLEME_EXECUTION)).prefetch_related('matieres', 'niveaux')
            else:
              propositions = PropositionLivre.objects.filter(Q(pays__id=pays) & ~Q(etat=PropositionLivre.Etat.PROBLEME_EXECUTION)).prefetch_related('matieres', 'niveaux')
        elif (not (niveaux is None)):
            if((not(matieres is None)) and (not(nbPage is None)) and (not(nbChapitre is None))):
              propositions = PropositionLivre.objects.filter( 
                                            Q(nbre_pages__range=(int(nbPage) -10, int(nbPage) +10)) 
                                            & Q(nbre_chapitres__range=(int(nbChapitre) -1, int(nbChapitre) +1)) 
                                            & Q(matieres__id__in = matieres)
                                            & Q(niveaux__id__in = niveaux)
                                            & Q(pays__id=pays) & ~Q(etat=PropositionLivre.Etat.PROBLEME_EXECUTION)
                          ).prefetch_related('matieres', 'niveaux')
            else:
              propositions = PropositionLivre.objects.filter(Q(niveaux__id__in=niveaux) & Q(pays__id=pays) & ~Q(etat=PropositionLivre.Etat.PROBLEME_EXECUTION)).prefetch_related('matieres', 'niveaux')
        else:
            propositions = PropositionLivre.objects.filter(Q(pays__id=pays) & ~Q(etat=PropositionLivre.Etat.PROBLEME_EXECUTION)).prefetch_related('matieres', 'niveaux')

      paginator = PageNumberPagination()
      paginator.page_size = 20
      propositions = paginator.paginate_queryset(propositions, request)
      niveaux=[]
      matieres=[]
      for proposition in propositions:
        for matiere in proposition.matieres.all():
          matieres.append(matiere)
        for niveau in proposition.niveaux.all():
          niveaux.append(niveau)

      niveauxSerializer = NiveauSerializerTreeDownUp(niveaux, many =True)
      matieresSerializer = MatiereSerializer(matieres, many=True)
  
      niveaux = getListWithoutDuplicatedObject(niveauxSerializer.data)
      matieres = getListWithoutDuplicatedObject(matieresSerializer.data)

      propositionsSerializer = PropositionLivreSerializer(propositions, many=True, context={"request": request})
      propositions = propositionsSerializer.data
      
      data = {'propositionsLivres': propositions, 'matieres': matieres, 'niveaux': niveaux}  
      return paginator.get_paginated_response(data) 
    except Exception as e:
        print(str(e))
        return Response('error', status=status.HTTP_400_BAD_REQUEST)
     

@permission_classes ((AllowAny,))
class GetAllEpreuvePropositionsWithRelatives(views.APIView):
  def get (self, request, format = None):
    try:
      matieres = request.query_params.get('matieres')
      nbPage = request.query_params.get('nbPage')

      niveaux = request.query_params.get('niveaux')
      ids = request.query_params.get('ids')
      pays = request.query_params.get('pays')

      typeEpreuve = request.query_params.get('typeEpreuve')
      numero = request.query_params.get('numero')
      anneeScolaire = request.query_params.get('anneeScolaire')
      ecole = request.query_params.get('ecole')

      if pays:
        pays = int(pays)
      
      if niveaux:
        niveaux = json.loads(niveaux)

      if matieres:
        matieres = json.loads(matieres)

      if nbPage:
        nbPage = int(nbPage)

      if typeEpreuve:
        typeEpreuve = int(typeEpreuve)

      if numero:
        numero = int(numero)

      if ecole:
        ecole = int(ecole)

      user = request.user

      propositions = None
      print('okay')
      if pays:
        if (not (ids is None)):
            ids = json.loads(ids)
            if len(ids) != 0:
              propositions = PropositionEpreuve.objects.filter(Q(id__in=ids) & Q(pays__id=pays) & ~Q(etat=PropositionEpreuve.Etat.PROBLEME_EXECUTION)).prefetch_related('matieres', 'niveaux', 'type_epreuve', 'ecole', 'documents')
              print('okayssssssss')
        
        elif (not (niveaux is None)):
            print('okayzzzzzzzzzzzzzz0')
            if((not(matieres is None)) and (not(nbPage is None)) and (not(typeEpreuve is None)) 
               and (not(anneeScolaire is None)) and (not(numero is None)) and (not(ecole is None))):
              print('okayzzzzzzzzzzzzzz1')
              propositions = PropositionEpreuve.objects.filter( 
                        Q(utilisateur=user) & Q(pays__id=pays) & Q(niveaux__id__in = niveaux)
                        & Q(matieres__id__in = matieres) & (Q(type_epreuve__id = typeEpreuve) | Q(type_epreuve = None))
                        & (Q(ecole__id = ecole) | Q(ecole = None)) 
                        & Q(numero__range=(int(numero) -1, int(numero) +1)) 
                        & Q(nbre_pages__range=(int(nbPage) -1, int(nbPage) +1))
                        & Q(annee_scolaire__icontains=anneeScolaire.strip())   
                        & ~Q(etat=PropositionEpreuve.Etat.PROBLEME_EXECUTION)
                      ).prefetch_related('matieres', 'niveaux', 'type_epreuve', 'ecole', 'documents')
              print('okayzzzzzzzzzzzzzz2')

      print('okaytttttttttttttttt')
      paginator = PageNumberPagination()
      paginator.page_size = 20
      propositions = paginator.paginate_queryset(propositions, request)
      niveaux=[]
      matieres=[]
      for proposition in propositions:
        for matiere in proposition.matieres.all():
          matieres.append(matiere)
        for niveau in proposition.niveaux.all():
          niveaux.append(niveau)

      niveauxSerializer = NiveauSerializerTreeDownUp(niveaux, many =True)
      matieresSerializer = MatiereSerializer(matieres, many=True)
  
      niveaux = getListWithoutDuplicatedObject(niveauxSerializer.data)
      matieres = getListWithoutDuplicatedObject(matieresSerializer.data)

      propositionsSerializer = PropositionEpreuveSerializer2(propositions, many=True, context={"request": request})
      propositions = propositionsSerializer.data
      
      data = {'propositionsEpreuve': propositions, 'matieres': matieres, 'niveaux': niveaux}  
      return paginator.get_paginated_response(data) 
    except Exception as e:
      print(str(e))
      return Response('error', status=status.HTTP_400_BAD_REQUEST)
     
@permission_classes((AllowAny, ))
class SignUpView(views.APIView):
   
   def get_initial(firstname, lastname):
      if (not(firstname or lastname)):
         return None
      else:
         initial = ""
         firstname = firstname.split(" ")
         for i in range(0, len(firstname)):
            if (firstname[i]):
               initial = initial + firstname[i][0:1].upper()

         lastname = lastname.split(" ")
         for i in range(0, len(lastname)):
            if (lastname[i]):
               initial = initial + lastname[i][0:1].upper()
         return initial
          
   
   def post(self, request, format=None):
        if(request.data.get('email') and request.data.get('statut') and request.data.get('first_name') and request.data.get('last_name')
           and request.data.get('password') and request.data.get('indicatif')):
            
            profil = None
            user = None
            try:
              print(request.data)
              statut = Statut.objects.get(id = request.data.pop('statut'))
              if ((statut.rang == Statut.Rank.ELEVE) or (statut.rang == Statut.Rank.ETUDIANT)):
                niveau = None
                n = request.data.pop('niveau')
                if n:
                  n = int(n)
                  niveau = Niveau.objects.get(id = n)

                pays = None
                indicatif = request.data.get('indicatif')
                if (indicatif and (indicatif.find('+') == -1)):
                  indicatif = '+' + indicatif.strip()
                  
                pays = Pays.objects.get(indicatif = indicatif)

                profil = ProfilEleve.objects.create(niveau=niveau)
                user = Utilisateur.objects.create_user(statut=statut, pays=pays, eleve=profil, first_name=request.data.get('first_name')
                      , last_name=request.data.get('last_name') , email=request.data.get('email')
                      , indicatif=indicatif, tel=request.data.get('tel'), password=request.data.get('password'))
                user.infos_basic_updated_at = timezone.now()
                
                initial = SignUpView.get_initial(user.first_name, user.last_name)
                if initial:
                  user.username = initial + str(user.id)
                else:
                  user.username = str(user.id)
                user.save()
              
              elif (statut.rang == Statut.Rank.PROFESSEUR):
                
                pays = None
                indicatif = request.data.get('indicatif')
                if (indicatif and (indicatif.find('+') == -1)):
                  indicatif = '+' + indicatif.strip()
                    
                pays = Pays.objects.get(indicatif = indicatif)
      
                profil = ProfilProfesseur.objects.create()


                profil.prenom=request.data.get('first_name')
                profil.nom=request.data.get('last_name')

                profil.message = "Bonjour Pr. " + profil.nom + ", pour vous permettre d'avoir plus de chance de décrocher des cours particuliers à tout moment, il faut que l'on puisse faire grandir la communauté d'élèves. Commençons par partager l'app avec vos élèves. Vous pourrez le faire à la dernière page de l'App. N'hésitez pas à inviter aussi vos collègues professeurs.\n\nVeuillez aussi assurer que votre dossier de candidature situé en dessous est complet avec les éléments justificatifs."
                
                
                niveaux_ids_selected = request.data.get('niveaux')
                matieres_ids_selected = request.data.get('matieres')
                if (niveaux_ids_selected):
                  niveaux = Niveau.objects.filter(id__in = niveaux_ids_selected)

                  # Enregistrement de toute la hiérarchie des niveaux sélectionnés
                  niveaux_avec_parents = []
                  niveaux_uniques = []
                  if (niveaux):
                    for niveau in niveaux:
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

                  
                  
                  profil.niveaux_enseignes.set(niveaux_uniques)
                
                if (matieres_ids_selected):
                  matieres = Matiere.objects.filter(id__in=matieres_ids_selected)
                  profil.matieres_enseignees.set(matieres)

                profil.save()

                user = Utilisateur.objects.create_user(statut=statut, pays=pays, professeur=profil, first_name=request.data.get('first_name')
                    , last_name=request.data.get('last_name') , email=request.data.get('email')
                    , indicatif=indicatif, tel=request.data.get('tel'), password=request.data.get('password'))
                  
                user.infos_basic_updated_at = timezone.now()

                initial = SignUpView.get_initial(user.first_name, user.last_name)
                if initial:
                  user.username = initial + str(user.id)
                else:
                  user.username = str(user.id)
                user.save()
              
              else:
                return Response('Error', status=status.HTTP_400_BAD_REQUEST) 

              return Response('Registred', status=status.HTTP_201_CREATED)          
            except Exception as e:
              print(str(e))
              if (profil and profil.id):
                profil.delete()

              if (user and user.id):
                user.delete()

              return Response('Error', status=status.HTTP_400_BAD_REQUEST)      
        return Response('Error', status=status.HTTP_400_BAD_REQUEST) 
   
   def put(self, request, email, format=None):
          user = Utilisateur.objects.get(email = email)
          if(user and user.id and request.data.get('resetPwd') and user.statut and ((user.statut.rang == Statut.Rank.ELEVE) or (user.statut.rang == Statut.Rank.ETUDIANT) or (user.statut.rang == Statut.Rank.PROFESSEUR))):
            try:
              user.set_password(request.data.get('resetPwd'))
              user.save()
              token = ""
              try:
                token = Token.objects.get(user = user)
                token.delete()
              except Exception as e:
                print(str(e))
              token = Token.objects.create(user = user)
              return Response('Mot de passe reinitialized!', status= status.HTTP_200_OK)
            except Exception as e:
              print(str(e))
              return Response('Erreur', status=status.HTTP_400_BAD_REQUEST)
          return Response('Erreur', status=status.HTTP_400_BAD_REQUEST)

@permission_classes((AllowAny, ))
class GetEcoluxCompanyInfos(views.APIView):
    def get(self, request, format=None):
        try:
          ecoluxCompany = EcoluxCompany.objects.all()
          if ecoluxCompany and (len(ecoluxCompany) > 0):
            ecoluxCompany = ecoluxCompany[0]
          ecoluxCompanySerializer = EcoluxCompanySerializer(ecoluxCompany, many=False)
          data = {'ecoluxCompany': ecoluxCompanySerializer.data}
          return Response(data, status=status.HTTP_200_OK)
        except Exception as e:
          print(str(e))
          return Response('error', status=status.HTTP_400_BAD_REQUEST)


@permission_classes((AllowAny, ))
class EmailView(views.APIView):
    def get(self, request):
        subject = self.request.GET.get('subject')
        txt_ = self.request.GET.get('text')
        html_ = self.request.GET.get('html')
        recipient_list = self.request.GET.get('recipient_list')
        from_email = DEFAULT_FROM_EMAIL

        if subject is None and txt_ is None and html_ is None and recipient_list is None:
            return Response('error', status=status.HTTP_400_BAD_REQUEST)
        elif html_ is not None and txt_ is not None:
            return Response('error', status=status.HTTP_400_BAD_REQUEST)
        elif html_ is None and txt_ is None:
            return Response('error', status=status.HTTP_400_BAD_REQUEST)
        elif recipient_list is None:
            return Response('error', status=status.HTTP_400_BAD_REQUEST)
        elif subject is None:
            return Response('error', status=status.HTTP_400_BAD_REQUEST)
        else:
            
            sent_mail = None
            
            print(type(recipient_list))
            print(len(recipient_list))
            print(recipient_list)


            """if ("gmail.com" in recipient_list): 
                # Create a custom connection
                connection = EmailBackend(
                    host=GMAIL_EMAIL_HOST,
                    port=587,
                    username=GMAIL_EMAIL_HOST_USER,
                    password=GMAIL_EMAIL_HOST_PASSWORD,
                    use_tls=True
                )
                
                # Create email message
                email = EmailMessage(
                    subject=subject,
                    body=txt_,
                    from_email=GMAIL_EMAIL_HOST_USER,
                    to=recipient_list.split(','),
                    connection=connection
                )

                sent_mail = email.send()
            
            else:"""
                
            # Create a custom connection
            connection = EmailBackend(
                host=DOMAIN_EMAIL_HOST,
                port=587,
                username=DOMAIN_EMAIL_HOST_USER,
                password=DOMAIN_EMAIL_HOST_PASSWORD,
                use_tls=True
            )
                
            # Create email message
            email = EmailMessage(
                subject=subject,
                body=txt_,
                from_email=DOMAIN_EMAIL_HOST_USER,
                to=recipient_list.split(','),
                connection=connection
            )

            sent_mail = email.send()

            if sent_mail:
              return Response({'msg': sent_mail}, status=status.HTTP_200_OK)
            else:
              return Response({'msg': sent_mail}, status=status.HTTP_400_BAD_REQUEST)
   

@permission_classes((AllowAny, ))
class IsExistingEmail(views.APIView):
    def get_object (self, email):
       try:
          return Utilisateur.objects.get(email = email)
       except Utilisateur.DoesNotExist:
          return None
       
    def  get(self, request, email, format=None): 
        user = self.get_object(email=email)
        response = {"userExists": None}
        if (user):
          response["userExists"] = True
        else: 
          response["userExists"] = False
        return Response(json.dumps(response))


@permission_classes((AllowAny, ))
class EverythingRelatedToStatus(views.APIView):
    def get(self, request, format=None):
        indicatif = request.query_params.get('indicatifPays')

        if (indicatif and (indicatif.find('+') == -1)):
           indicatif = '+' + indicatif.strip()

        if indicatif and (indicatif.find('+') > -1):
          statuts = Statut.objects.prefetch_related('niveaux') 
          niveaux = []
          for statut in statuts:
            for niveau in statut.niveaux.filter(pays__indicatif__iexact=indicatif):
                niveaux.append(niveau)
          statutsSerializer = StatutSerializer(statuts, many=True)
          niveauxSerializer = NiveauSerializerTreeUpDown(niveaux, many=True, context={'indicatif': indicatif})
          niveaux = getListWithoutDuplicatedObject(niveauxSerializer.data)
          statuts = getListWithoutDuplicatedObject(statutsSerializer.data)
          data = {'statuts': statuts, 'niveaux': niveaux}
          return Response(data, status=status.HTTP_200_OK)
        else:
          return Response('error', status=status.HTTP_400_BAD_REQUEST)
           

@permission_classes((AllowAny,))
class NiveauView(views.APIView):
    def get(self, request, format=None):
      pays = request.query_params.get('pays')
      niveau = request.query_params.get('niveau')

      if (niveau == 'undefined'):
          niveau = None

      if not (pays is None):
        try:
          pays = int(pays)

          if (not (niveau is None)):
            print(niveau)
            niveau = int(niveau)
            niveau = Niveau.objects.get(id=niveau)
        
          queryset = Niveau.objects.filter(pays__id=pays, niveau_parent=niveau)
          queryset_serialized = NiveauSerializer(queryset, many=True)
          return Response(queryset_serialized.data)
        except Exception as e:
          print(str(e))
          return Response('error', status=HTTP_400_BAD_REQUEST)
      return Response('error', status=HTTP_400_BAD_REQUEST)

    

@permission_classes((AllowAny,))
class MatiereView(views.APIView):
    def get(self, request, format=None):
      try:
        niveaux_ids_selected = request.query_params.get('niveaux_ids_selected')

        if niveaux_ids_selected:
            niveaux_ids_selected = json.loads(niveaux_ids_selected)

        matieres = None
        if niveaux_ids_selected and (len(niveaux_ids_selected) > 0):
            matieres = Matiere.objects.filter(
                niveaux__id__in=niveaux_ids_selected
            ).distinct()
        else:
            matieres = Matiere.objects.filter(niveaux__isnull=True).distinct()

        matieres_serialized = MatiereSerializer(matieres, many=True)
        return Response({"matieres": matieres_serialized.data}, status=status.HTTP_200_OK)
      
      except Exception as e:
          print(str(e))
          return Response('error', status=HTTP_400_BAD_REQUEST)


class MatiereDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Matiere.objects.all()
  serializer_class = MatiereSerializer


@permission_classes((AllowAny, ))
class LivreList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Livre.objects.all()
  serializer_class = LivreSerializer
  filterset_class = LivreFilter
  search_fields = (
      '^nom', '^aliases',
  )
  ordering_fields = (
      'nom')

@permission_classes((AllowAny, ))
class LivreDetail(generics.RetrieveUpdateDestroyAPIView):

  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Livre.objects.all().prefetch_related('branches','matieres','classes','niveaux','chapitres')
  serializer_class = LivreSerializer


class ChapitreList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset=None#queryset = Chapitre.objects.all()
  serializer_class=None#serializer_class = ChapitreSerializer
  search_fields = (
      '^titre',
  )
  ordering_fields = (
      'titre')


class ChapitreDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new

  queryset=None#queryset = Chapitre.objects.all()
  serializer_class=None#serializer_class = ChapitreSerializer


class ExoList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset=None#queryset = Exo.objects.all()
  serializer_class=None#serializer_class = ExoSerializer


class ExoDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset=None#queryset = Exo.objects.all().prefetch_related('solutions')
  serializer_class=None#serializer_class = ExoSerializer


class BrancheList(views.APIView):
    def get(self, request, format=None):
        indicatif = request.query_params.get('indicatifPays')
        classe = request.query_params.get('classe')
        
        if (indicatif and classe):
            classe = int(classe)
            if (indicatif.find('+') == -1):
              indicatif = '+' + indicatif.strip()   
            
            branches=None#branches = Branche.objects.filter(classe=int(classe), pays__indicatif=indicatif)
            branchesSerializer=None#branchesSerializer = BrancheSerializer(branches, many=True)
            return Response(branchesSerializer.data, status=status.HTTP_200_OK)
        else:
            return Response('error', status=status.HTTP_400_BAD_REQUEST)
      

  


class BrancheDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset=None#queryset = Branche.objects.all()
  serializer_class=None#serializer_class = BrancheSerializer


class UtilisateurList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Utilisateur.objects.all()
  serializer_class = UtilisateurSerializer


class UtilisateurDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Utilisateur.objects.all()
  serializer_class = UtilisateurSerializer


class CategorieList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Categorie.objects.all()
  serializer_class = CategorieSerializer


class CategorieDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Categorie.objects.all()
  serializer_class = CategorieSerializer




class ImagePDFView(generics.ListCreateAPIView):

  def __init__(self) -> None:
    self._W, _H = (21*cm, 29.7*cm)
    self.A4 = (self._W, _H)

  def get(self, request, *args, **kwargs):
      # Get the list of image paths from the database
      response = requests.get(
          'http://' + ADDRESS_SERVER + ':8000/api/solutions/'+str(kwargs['pk'])+'/')
      data1 = response.json()
      image_paths = data1['photos']

      # Create a buffer to receive PDF data.
      buffer = BytesIO()

      # Create the PDF object, using the buffer as its "file."
      doc = SimpleDocTemplate(buffer, pagesize=self.A4)

      # Create a container for the table data and column widths
      data = []
      col_widths = []

      # Loop through each image path and create an Image object with resized image
      for path in image_paths:
          # Open the image and resize it to fit the page
          img = PILImage.open(requests.get(path['url'], stream=True).raw)
          img_data = BytesIO()
          img.save(img_data, format='JPEG')

          # Create a new row for the image
          row_data = [Image(img_data, width=7.5 * inch, height=5.5 * inch)]
          data.append(row_data)

          # Set the column width for the new row
          col_widths.append(self._W)

      # Create the table and apply styles
      table = Table(data, colWidths=col_widths)
      table.setStyle(TableStyle([
          ('BACKGROUND', (0, 0), (-1, -1), colors.white),
          ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
          ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
          ('INNERGRID', (0, 0), (-1, -1), 0.25, colors.black),
      ]))

      # Rotate the table to display images vertically
      table.rotate = 90

      # Add the table to the PDF document
      elements = [table]
      doc.build(elements)

      # Get the value of the BytesIO buffer and write it to the response.
      response = HttpResponse(content_type='application/pdf')
      response['Content-Disposition'] = 'attachment; filename="image_table.pdf"'
      pdf = buffer.getvalue()
      buffer.close()
      response.write(pdf)
      return response



@permission_classes((AllowAny,))
class GetGlobalDataView(views.APIView):
    def get(self, request, format=None):
      print('Ok0')
      try:
          print('Ok1')
          globalData = GlobalData.objects.all()
          if globalData and (len(globalData) > 0):
              print('Ok2')
              globalData = globalData[0]
              globalDataSeralizer = GlobalDataSerializer(globalData, many=False, context={"request": request})
              print('Ok3')
              return Response ({"globalDataObject": globalDataSeralizer.data}, status=HTTP_200_OK)
          print('Ok')
          return Response({}, status=HTTP_200_OK)
      except Exception as e:
          print(str(e))
          return Response('error', status=HTTP_400_BAD_REQUEST)


@csrf_exempt
@api_view(["POST"])
@permission_classes((AllowAny,))
def login(request):
    email = request.data.get("email")
    password = request.data.get("password")
    if email is None or password is None:
        return Response({'error': 'Please provide both email and password'},
                        status=HTTP_400_BAD_REQUEST)
    utilisateur = authenticate(email=email, password=password)
    if not utilisateur:
        return Response({'error': 'Invalid Credentials'},
                        status=HTTP_404_NOT_FOUND)
    
    token, _ = Token.objects.get_or_create(user=utilisateur)
    userResponse = UtilisateurSerializer(token.user, context={"request": request})
    return Response({'token': token.key, 'user': userResponse.data},
                    status=HTTP_200_OK)


class LogoutView(views.APIView):
    def post(self, request, format=None):
        logout(request)
        return Response(None, status=status.HTTP_204_NO_CONTENT)


class ProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user


"""class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer"""



class PhotoSolutionList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = PhotoSolution.objects.all()
  serializer_class = PhotoSolutionSerializer


class PhotoDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = PhotoSolution.objects.all()
  serializer_class = PhotoSolutionSerializer



class GetActForAllActionsView(views.APIView):
    def get(self, request, format=None):
          print('Ok0')
          try:
              user = request.user

              actions = ActForAll.objects.filter(visibility = ActForAll.ActionVisibility.PUBLIC)

              protectedActions = ActForAll.objects.filter(visibility = ActForAll.ActionVisibility.PROTECTED)
              #Parcourir les tables de classement correspondantes pour voir si l'utilisateur est classé
              for pAction in protectedActions:
                  if (pAction.action_name == ActForAll.ActionName.PRODUCTION_VIDEO_SCIENTIFIQUE):
                      result = z1_classement_production_de_videos_scientifiques.objects.filter(user = user)
                      if(len(result) == 1):
                          actions.append(pAction)

              privateActions = ActForAll.objects.filter(visibility = ActForAll.ActionVisibility.PRIVATE)
              for pAction in privateActions:
                 pass
                 #repeter instructions


              actionIds = []
              for a in actions:
                 actionIds.append(a.id)
            
              allActions = ActForAll.objects.filter(id__in = actionIds)


              actionsSerializer = ActForAllSerializer(allActions, many=True)
              return Response (actionsSerializer.data, status = HTTP_200_OK)
          except Exception as e:
              print(str(e))
              return Response('error', status=HTTP_400_BAD_REQUEST)
          


class GetActForAllRankingView(views.APIView):
    def get(self, request, format=None):
          print('Ok0')
          try:
              actionId = request.query_params.get('actionId')

              if not (actionId is None):
                  actionId = int(actionId)
              

              if actionId:
                  action = ActForAll.objects.get(id = actionId)
                  actionSerializer = ActForAllSerializer(action, many=False)

                  size = 10
                  ranking = []
                  if (action.action_name == ActForAll.ActionName.APPORT_DOC):
                      user = request.user

                      ranking = z1_classement_apport_de_docs.objects.filter(pays = user.pays)
                      
                      paginator = PageNumberPagination()
                      paginator.page_size = size
                      
                      ranking = paginator.paginate_queryset(ranking, request)
                      rankingSerializer = z1_classement_apport_de_docs_serializer(ranking, many = True)

                      currentUserRank = z1_classement_apport_de_docs.objects.filter(user=user)
                      if currentUserRank:
                        currentUserRank = currentUserRank[0]
                        CURSerializer = z1_classement_apport_de_docs_serializer(currentUserRank, many=False, context={"request": request})
                        currentUserRank = CURSerializer.data

                      return paginator.get_paginated_response({'ranking' : rankingSerializer.data, 'currentUserRank': currentUserRank, 'pageSize': size, 'action': actionSerializer.data})
                  
                  elif (action.action_name == ActForAll.ActionName.APPORT_CAHIER):
                      user = request.user

                      ranking = z1_classement_apport_de_cahiers.objects.filter(pays = user.pays)
                      
                      paginator = PageNumberPagination()
                      paginator.page_size = size
                      
                      ranking = paginator.paginate_queryset(ranking, request)
                      rankingSerializer = z1_classement_apport_de_cahiers_serializer(ranking, many = True)

                      currentUserRank = z1_classement_apport_de_cahiers.objects.filter(user=user)
                      if currentUserRank:
                        currentUserRank = currentUserRank[0]
                        CURSerializer = z1_classement_apport_de_cahiers_serializer(currentUserRank, many=False, context={"request": request})
                        currentUserRank = CURSerializer.data

                      return paginator.get_paginated_response({'ranking' : rankingSerializer.data, 'currentUserRank': currentUserRank, 'pageSize': size, 'action': actionSerializer.data})
                  
                  elif (action.action_name == ActForAll.ActionName.PARTAGE_SOLUTION):
                      user = request.user

                      ranking = z1_classement_partage_de_solution.objects.filter(pays = user.pays)
                      
                      paginator = PageNumberPagination()
                      paginator.page_size = size
                      
                      ranking = paginator.paginate_queryset(ranking, request)
                      rankingSerializer = z1_classement_partage_de_solution_serializer(ranking, many = True)

                      currentUserRank = z1_classement_partage_de_solution.objects.filter(user=user)
                      if currentUserRank:
                        currentUserRank = currentUserRank[0]
                        CURSerializer = z1_classement_partage_de_solution_serializer(currentUserRank, many=False, context={"request": request})
                        currentUserRank = CURSerializer.data

                      return paginator.get_paginated_response({'ranking' : rankingSerializer.data, 'currentUserRank': currentUserRank, 'pageSize': size, 'action': actionSerializer.data})
                  
                  elif (action.action_name == ActForAll.ActionName.MISE_EN_CONTACT_PRECIEUSE):
                      user = request.user

                      ranking = z1_classement_mise_en_contact_precieuse.objects.filter(pays = user.pays)
                      
                      paginator = PageNumberPagination()
                      paginator.page_size = size
                      
                      ranking = paginator.paginate_queryset(ranking, request)
                      rankingSerializer = z1_classement_mise_en_contact_precieuse_serializer(ranking, many = True)

                      currentUserRank = z1_classement_mise_en_contact_precieuse.objects.filter(user=user)
                      if currentUserRank:
                        currentUserRank = currentUserRank[0]
                        CURSerializer = z1_classement_mise_en_contact_precieuse_serializer(currentUserRank, many=False, context={"request": request})
                        currentUserRank = CURSerializer.data

                      return paginator.get_paginated_response({'ranking' : rankingSerializer.data, 'currentUserRank': currentUserRank, 'pageSize': size, 'action': actionSerializer.data})
                  
                  elif (action.action_name == ActForAll.ActionName.INVITATION_ELEVE):
                      user = request.user

                      ranking = z1_classement_invitation_eleves.objects.filter(pays = user.pays)
                      
                      paginator = PageNumberPagination()
                      paginator.page_size = size
                      
                      ranking = paginator.paginate_queryset(ranking, request)
                      rankingSerializer = z1_classement_invitation_eleves_serializer(ranking, many = True)

                      currentUserRank = z1_classement_invitation_eleves.objects.filter(user=user)
                      if currentUserRank:
                        currentUserRank = currentUserRank[0]
                        CURSerializer = z1_classement_invitation_eleves_serializer(currentUserRank, many=False, context={"request": request})
                        currentUserRank = CURSerializer.data

                      return paginator.get_paginated_response({'ranking' : rankingSerializer.data, 'currentUserRank': currentUserRank, 'pageSize': size, 'action': actionSerializer.data})
                  
                  elif (action.action_name == ActForAll.ActionName.INVITATION_PROF):
                      user = request.user

                      ranking = z1_classement_invitation_professeurs.objects.filter(pays = user.pays)
                      
                      paginator = PageNumberPagination()
                      paginator.page_size = size
                      
                      ranking = paginator.paginate_queryset(ranking, request)
                      rankingSerializer = z1_classement_invitation_professeurs_serializer(ranking, many = True)

                      currentUserRank = z1_classement_invitation_professeurs.objects.filter(user=user)
                      if currentUserRank:
                        currentUserRank = currentUserRank[0]
                        CURSerializer = z1_classement_invitation_professeurs_serializer(currentUserRank, many=False, context={"request": request})
                        currentUserRank = CURSerializer.data

                      return paginator.get_paginated_response({'ranking' : rankingSerializer.data, 'currentUserRank': currentUserRank, 'pageSize': size, 'action': actionSerializer.data})
                  
                  elif (action.action_name == ActForAll.ActionName.PRODUCTION_VIDEO_SCIENTIFIQUE):
                      user = request.user

                      #This is Protected ranking: must be viewed only by its current players not everyone

                      currentUserRank = z1_classement_production_de_videos_scientifiques.objects.filter(user=user)
                      if currentUserRank:
                          currentUserRank = currentUserRank[0]
                          CURSerializer = z1_classement_production_de_videos_scientifiques_serializer(currentUserRank, many=False, context={"request": request})
                          currentUserRank = CURSerializer.data

                          ranking = z1_classement_production_de_videos_scientifiques.objects.filter(pays = user.pays)
                          
                          paginator = PageNumberPagination()
                          paginator.page_size = size
                          
                          ranking = paginator.paginate_queryset(ranking, request)
                          rankingSerializer = z1_classement_production_de_videos_scientifiques_serializer(ranking, many = True)
                          ranking = rankingSerializer.data

                          return paginator.get_paginated_response({'ranking' : ranking, 'currentUserRank': currentUserRank, 'pageSize': size, 'action': actionSerializer.data})

                      else:
                          return Response('User Not Ranked', status=HTTP_200_OK)

              return Response('Not Found', status=HTTP_400_BAD_REQUEST)
          except Exception as e:
              print(str(e))
              return Response('error', status=HTTP_400_BAD_REQUEST)
          

class DeepLinkDefiExoView(views.APIView):
    def get(self, request, format=None):
        user = request.user
        livre = request.query_params.get('livre')
        epreuve = request.query_params.get('epreuve')
        partie = request.query_params.get('partie')
        chemin = request.query_params.get('chemin')
        
        livre = int(livre)
        epreuve = int(epreuve)
        partie = int(partie)
        if (not chemin is None):
            if (chemin and chemin.strip()):
                if ("," in chemin):
                    chemin = chemin.split(",")
                else:
                    chemin = [chemin]
            else:
                chemin = []
        else:
            chemin = []

        for i in range(0, len(chemin)):
            chemin[i] = int(chemin[i])

        if ((livre or epreuve) and partie and user and user.id):
            try:
                if (livre):
                    print("livre")
                    livre = Livre.objects.prefetch_related('matieres', 'niveaux').get(id = livre)
                    livre = LivreSerializer(livre, many=False, context={"request": request}).data                
                if (epreuve):
                    print("epreuve")
                    epreuve = Epreuve.objects.get(id = epreuve)
                    epreuve = EpreuveSerializer(epreuve, many=False, context={"request": request}).data
                partie = Partie.objects.get(id = partie)
                if (partie and (partie.category == Partie.CATEGORY.EXO)):
                    print("partie")
                    partie = PartieSerializer(partie, many=False).data
                    return Response({'livre': livre, 'epreuve': epreuve
                            , 'partie': partie, 'chemin': chemin}
                            , status=status.HTTP_200_OK)

                return Response('error', status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                print(str(e))
                return Response('error', status=status.HTTP_400_BAD_REQUEST)
            
        return Response ('error', status=status.HTTP_400_BAD_REQUEST)


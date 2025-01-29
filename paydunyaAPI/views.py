from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND,
    HTTP_200_OK,
    HTTP_201_CREATED
)
from rest_framework import views
from rest_framework.response import Response
import json, hashlib
from django.utils import timezone
from datetime import timedelta
from paydunyaAPI.models import (PaydunyaPaymentModel, Pass, PassProfesseur, PaydunyaIPNModel)
from recherches.models import (Utilisateur, Celebrity, Statut)
from paydunyaAPI.serializers import PaydunyaPaymentSerializer, PassSerializer
from recherches.serializers import (UtilisateurSerializer, CelebritySerializer) 
from ecolux.settings import PAYDUNYA_ACCESS_TOKENS, PAYDUNYA_STORE_INFOS, ALLOWED_HOSTS, APP_VERSION_IN_STORE
import paydunya
import socket   
from recherches.custom_methods import (select_random_celebrity, is_more_than_x_days, is_more_than_x_hours)


@permission_classes((AllowAny, ))
class CheckPaymentView(views.APIView):
    def get(self, request, format=None):
        billToken = request.query_params.get('billToken')
        userId = request.query_params.get('userId')
        userStatus = request.query_params.get('userStatus')
        if(billToken and userId and int(userId) and userStatus and int(userStatus)):
            userId = int(userId)
            userStatus = int(userStatus)
            paydunya.api_keys = PAYDUNYA_ACCESS_TOKENS
            invoice = paydunya.Invoice()
            successful, response = invoice.confirm(str(billToken))
            if successful:
                #print(response)
                #print(response['status'])
                if (response['status'] == 'completed'):
                  if ((userStatus == Statut.Rank.ELEVE) or (userStatus == Statut.Rank.ETUDIANT)):
                      user = Utilisateur.objects.get(id=userId)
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
                      
                      PaydunyaPaymentModel.objects.create(
                          response_code = response['response_code'],
                          response_text = response['response_text'],
                          token = response['invoice']['token'],
                          client_name = response['customer']['name'],
                          client_phone = response['customer']['phone'],
                          client_mail = response['customer']['email'],
                          total_amount = response['invoice']['total_amount'],
                          description = response['invoice']['description'],
                          source = PaydunyaPaymentModel.PAYMENT_SOURCE.PASS_ELEVE,
                          mode = response['mode'],
                          receipt_url = response['receipt_url'],
                          utilisateur = user
                      )

                      userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                      return Response({'user': userSerializer.data}, status=HTTP_201_CREATED)
                  elif (userStatus == Statut.Rank.PROFESSEUR):
                      user = Utilisateur.objects.get(id=userId)
                      if (user and user.professeur):
                          if (user.professeur.passPaid):
                              user.professeur.passRenew = timezone.now()

                          else:
                              user.professeur.passPaid = True
                              if (not user.professeur.passSince):
                                  user.professeur.passSince = timezone.now()
                                  user.professeur.passRenew = user.professeur.passSince
                              else:
                                  user.professeur.passRenew = timezone.now()

                          user.professeur.passTo = user.professeur.passRenew + timedelta(days=PassProfesseur.PASS_BAIL)

                          user.professeur.nbre_potentiels_clients_since_pass_paid = 0

                          user.professeur.save()

                          PaydunyaPaymentModel.objects.create(
                            response_code = response['response_code'],
                            response_text = response['response_text'],
                            token = response['invoice']['token'],
                            client_name = response['customer']['name'],
                            client_phone = response['customer']['phone'],
                            client_mail = response['customer']['email'],
                            total_amount = response['invoice']['total_amount'],
                            description = response['invoice']['description'],
                            source = PaydunyaPaymentModel.PAYMENT_SOURCE.PASS_PROFESSEUR,
                            mode = response['mode'],
                            receipt_url = response['receipt_url'],
                            utilisateur = user
                          )

                          userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                          return Response({'user': userSerializer.data}, status=HTTP_201_CREATED)
                        
                elif (response['status'] == 'pending'):
                    return Response('Pending!', status=HTTP_200_OK)
                else:
                    return Response('Canceled!', status=HTTP_400_BAD_REQUEST)
            return Response('Error', status=HTTP_400_BAD_REQUEST)
        return Response('Error', status=HTTP_400_BAD_REQUEST)
    

@permission_classes((AllowAny, ))
class CheckPaymentFraisDossierView(views.APIView):
    def get(self, request, format=None):
        billToken = request.query_params.get('billToken')
        userId = request.query_params.get('userId')
        userStatus = request.query_params.get('userStatus')
        complementDossier = request.query_params.get('complementDossier')

        if(billToken and userId and int(userId) and userStatus and int(userStatus)):
            userId = int(userId)
            userStatus = int(userStatus)
            paydunya.api_keys = PAYDUNYA_ACCESS_TOKENS
            invoice = paydunya.Invoice()
            successful, response = invoice.confirm(str(billToken))
            if successful:
                #print(response)
                #print(response['status'])
                if (response['status'] == 'completed'):
                  if (userStatus == Statut.Rank.PROFESSEUR):
                      user = Utilisateur.objects.get(id=userId)
                      if (user and user.professeur):                          
                          source = None

                          if (complementDossier and complementDossier.lower().strip() == 'false'.lower().strip()):
                            user.professeur.passEtudeDossierPaid = True
                            user.professeur.passEtudeDossierPaidDate = timezone.now()
                            source = PaydunyaPaymentModel.PAYMENT_SOURCE.FRAIS_DOSSIER_PROFESSEUR

                          elif (complementDossier and complementDossier.lower().strip() == 'true'.lower().strip()):
                            user.professeur.passEtudeComplementDossierPaid = True
                            user.professeur.passEtudeComplementDossierPaidDate = timezone.now()
                            source = PaydunyaPaymentModel.PAYMENT_SOURCE.FRAIS_COMPLEMENT_DOSSIER_PROFESSEUR

                          else:
                            user.professeur.passEtudeDossierPaid = True
                            user.professeur.passEtudeComplementDossierPaid = True
                            user.professeur.passEtudeDossierPaidDate = timezone.now()
                            user.professeur.passEtudeComplementDossierPaidDate = timezone.now()
                            source = PaydunyaPaymentModel.PAYMENT_SOURCE.UNKNOWN

                          user.professeur.save()

                          PaydunyaPaymentModel.objects.create(
                            response_code = response['response_code'],
                            response_text = response['response_text'],
                            token = response['invoice']['token'],
                            client_name = response['customer']['name'],
                            client_phone = response['customer']['phone'],
                            client_mail = response['customer']['email'],
                            total_amount = response['invoice']['total_amount'],
                            description = response['invoice']['description'],
                            source = source,
                            mode = response['mode'],
                            receipt_url = response['receipt_url'],
                            utilisateur = user
                          )

                          userSerializer = UtilisateurSerializer(user, many=False, context={"request": request})
                          return Response({'user': userSerializer.data}, status=HTTP_201_CREATED)
                        
                elif (response['status'] == 'pending'):
                    return Response('Pending!', status=HTTP_200_OK)
                else:
                    return Response('Canceled!', status=HTTP_400_BAD_REQUEST)
            return Response('Error', status=HTTP_400_BAD_REQUEST)
        return Response('Error', status=HTTP_400_BAD_REQUEST)
    

class PassView(views.APIView):
    def get(self, request, format=None):
        user = request.user
        if(user and user.id):
            try:
                if user.last_login:
                    print("top")
                    if is_more_than_x_hours(user.last_login, 1):
                      print("x")
                      user.last_login = timezone.now()
                      user.logins_count = user.logins_count + 1
                      user.save()
                else:
                    print("bottom")
                    user.last_login = timezone.now()
                    user.logins_count = user.logins_count + 1
                    user.save()

                if (user.statut and ((user.statut.rang == Statut.Rank.ELEVE) or (user.statut.rang == Statut.Rank.ETUDIANT))):
                    passInfo = Pass.objects.all().prefetch_related('pays_pay_and_pass')
                    if passInfo and (len(passInfo) > 0):
                      passInfo = passInfo[0]
                    passInfo = PassSerializer(passInfo, many=False).data
                    user = UtilisateurSerializer(user, many=False, context={"request": request}).data

                    celebrity = select_random_celebrity(Celebrity.Usage.PAY_PASS_ELEVE)
                    print(celebrity)
                    celebritySerializer = CelebritySerializer(celebrity, many=False, context={'request': request})
                    
                    data = {'passInfo': passInfo, 'bail': Pass.PASS_BAIL
                            , 'amount_fcfa': Pass.AMOUNT_FCFA, 'amount_dollar': Pass.AMOUNT_DOLLAR
                            , 'STRATEGY_PASS_SUPPORTER': Pass.Strategy.PASS_SUPPORTER
                            , 'STRATEGY_PAY_AND_PASS': Pass.Strategy.PAY_AND_PASS
                            , 'user': user, 'APP_VERSION_IN_STORE': APP_VERSION_IN_STORE
                            , 'celebrity': celebritySerializer.data}
                    return Response(data, status=HTTP_200_OK)
                
                elif (user.statut and (user.statut.rang == Statut.Rank.PROFESSEUR)):
                    
                    user = UtilisateurSerializer(user, many=False, context={"request": request}).data
                    
                    celebrity = select_random_celebrity(Celebrity.Usage.PAY_PASS_PROFESSEUR)
                    celebritySerializer = CelebritySerializer(celebrity, many=False, context={'request': request})
                    
                    data = {'bail': PassProfesseur.PASS_BAIL
                            , 'amount_fcfa': PassProfesseur.AMOUNT_FCFA
                            , 'frais_dossier_fcfa': PassProfesseur.FRAIS_DOSSIER_FCFA
                            , 'frais_complement_dossier_fcfa': PassProfesseur.FRAIS_COMPLEMENT_DOSSIER_FCFA
                            , 'delais_exemption_paiement_frais_dossier': PassProfesseur.DELAIS_EXEMPTION_PAIEMENT_FRAIS_DOSSIER
                            , 'amortissement': PassProfesseur.SEUIL_NOMBRE_POTENTIELS_CLIENTS_AMORTISSANT_PASS
                            , 'formulaire': PassProfesseur.FORMULAIRE
                            , 'complement_formulaire': PassProfesseur.COMPLEMENT_FORMULAIRE
                            , 'user': user, 'APP_VERSION_IN_STORE': APP_VERSION_IN_STORE
                            , 'celebrity': celebritySerializer.data}
                    return Response(data, status=HTTP_200_OK)
                
                else:
                    return Response('error', status=HTTP_400_BAD_REQUEST)
                
            except Exception:
                return Response('error', status=HTTP_400_BAD_REQUEST)
        return Response('error', HTTP_400_BAD_REQUEST)
                

# Create your views here.
#View for performing payments via Paydunya PAR API (redirection to paydunya)
class PayViaPaydunyaParAPIView(views.APIView):
    def post(self, request, format=None):
        user = request.user
        data = request.data
        if (data['total_amount'] > 0) and user and user.id:
            #print('amount got!')
            #preparing to use paydunya PAR API
            #Activate live mode
            paydunya.debug = False
            
            #Setting keys
            paydunya.api_keys = PAYDUNYA_ACCESS_TOKENS 
            store = paydunya.Store(name=PAYDUNYA_STORE_INFOS['name'], logo_url=PAYDUNYA_STORE_INFOS['logo_url']
                                   , tagline=data['tagline'])
            #facturation
            invoice = paydunya.Invoice(store)
            #print('amount got!')
            #confirmation sur nos serveurs à travers une notification de paiement
            #hostname=socket.gethostname()   
            #IPAddr=socket.gethostbyname(hostname)   
            #print("Your Computer Name is:"+hostname)   
            #print("Your Computer IP Address is:"+IPAddr)
            #check if it is an allowed host from settings
            #invoice.return_url = "http://"+IPAddr+":8000/paydunya/IPN/"
            #invoice.callback_url = "http://"+IPAddr+":8000/paydunya/IPN/"
            invoice.total_amount = data['total_amount']
            invoice.description = data['description']

            successful, response = invoice.create()
            if successful:
              return JsonResponse(response
                                  , status=HTTP_200_OK, safe=False)
            #print(str(response))
            return JsonResponse(response
                                  , status=HTTP_400_BAD_REQUEST, safe=False)

# View for getting Instant Payment Notifications from Paydunya Server
@permission_classes((AllowAny, ))
class PaydunyaIPNView(views.APIView):
    def post(self, request, format=None):
        """data = JSONParser().parse(request)
        #test if the request coming from PAYDUNYA
        if data['data']['hash'] == hashlib.sha512(PAYDUNYA_ACCESS_TOKENS['PAYDUNYA-MASTER-KEY'].encode('utf-8')).hexdigest():
            #print("This request comes from PAYDUNYA!")
            #restructure the JSON data to match the model structure 
            if (data['data']['status'] == 'completed'):
              
                PaydunyaIPNModel.objects.create(
                            response_code = data['data']['response_code'],
                            response_text = data['data']['response_text'],
                            token = data['data']['invoice']['token'],
                            client_name = data['data']['customer']['name'],
                            client_phone = data['data']['customer']['phone'],
                            client_mail = data['data']['customer']['email'],
                            total_amount = data['data']['invoice']['total_amount'],
                            description = data['data']['invoice']['description'],
                            mode = data['data']['mode'],
                            receipt_url = data['data']['receipt_url'],
                )

            return Response('good', status=HTTP_200_OK)
        else:
            print("This request doesn't come from PAYDUNYA!")
            return Response('error', status=HTTP_400_BAD_REQUEST)"""
        
        """"""
        
        return Response('good', status=HTTP_200_OK)
    
    def get(self, request, format=None):
        return Response('okay', status=HTTP_200_OK)


"""
{"response_code": "00", 
"response_text": "Transaction Found", 
"hash": "66e330fc70d3c5fe5f4d0a72cd1821f3a0b2216bfbd21babfe02a7675f2ce70a022e51a2c827c", 
"invoice": {
  "token": "uu0MM7rITKDxUxaOIW8Y", 
  "pal_is_on": false, 
  "items": {}, "taxes": {}, 
  "total_amount": 1000, 
  "total_amount_without_fees": "1000.00", 
  "description": "Renouvellement pass annuel \u00e0 1000 FCFA pour Sonene!", 
  "expire_date": "2024-02-01 23:22:07"
  }, 
  "custom_data": {
    "id": 2
  }, 
  "actions": {
    "cancel_url": "", 
    "callback_url": "", 
    "return_url": ""
  }, 
  "mode": "live", 
  "status": "completed", 
  "fail_reason": "", 
  "customer": {
    "name": "GoodWishes", 
    "phone": "774967072", 
    "email": "Thiandoummohammed@gmail.com", 
    "payment_method": "orange_money_senegal"
    }, 
    "receipt_identifier": "PYDUNA-7987460102885976", 
    "receipt_url": "https://paydunya.com/checkout/receipt/pdf/uu0MM7rITKDxUxaOIW8Y.pdf", 
    "provider_reference": "MP240201.2253.A92988"
    }
"""

"""
https://developers.paydunya.com/doc/FR/Python

{
  "data" : 
    {
     "response_code" : "00",
     "response_text" : "Transaction Found",
     "hash" : "66e330fc70d3c5fe5f4d0a72cd1821f3a0b2216baf3c0325ec488ebe0943492cbe2309ccd457983350373fbd21babfe02a7675f2ce70a022e51a2c827c8454c1",
     "invoice" : 
        {
         "items" : 
            {
             "item_0" : 
                {
                  "name" : "Chaussures Croco",
                  "quantity" : "3",
                  "unit_price" : "10000",
                  "total_price" : "30000",
                  "description" : "Chaussures faites en peau de crocrodile authentique qui chasse la pauvreté"
               },
             "item_1" : 
                {
                 "name" : "Chemise Glacée",
                 "quantity" : "1",
                 "unit_price" : "5000",
                 "total_price" : "5000",
                 "description" : ""
               }
           },
          "taxes" : 
            {
              "tax_0" : 
                {
                  "name" : "TVA (18%}",
                  "amount" : "6300"
               },
              "tax_1" : 
                {
                "name" : "Livraison",
                "amount" : "1000"
              }
      },
      "token": "test_Jh2T8skw1j",
      "total_amount" : "42300",
      "description" : "Paiement de 42300 FCFA pour article(s} achetés sur Magasin le Choco"
      },
      "custom_data" : 
        {
          "categorie" : "Jeu concours",
          "periode" : "Noël 2015",
          "numero_gagnant" : "5",
          "prix" : "Bon de réduction de 50%"
        },
      "actions" : 
        {
          "cancel_url" : "http://magasin-le-choco.com/cancel_url.aspx",
          "callback_url" : "http://magasin-le-choco.com/callback_url.aspx",
          "return_url" : "http://magasin-le-choco.com/return_url.aspx"
        },
      "mode" : "test",
      "status" : "completed",
      "customer" : 
        {
         "name" : "Alioune Faye",
         "phone" : "774563209",
         "email" : "aliounefaye@gmail.com"
        },
      "receipt_url" : "https://paydunya.com/sandbox-checkout/receipt/pdf/test_jkEdPY8SuG.pdf"
    }
}  


"""
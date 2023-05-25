from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from rest_framework.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND,
    HTTP_200_OK
)
import json, hashlib

from paydunyaAPI.models import PaydunyaPaymentModel
from paydunyaAPI.serializers import PaydunyaPaymentSerializer
from ecolux.settings import PAYDUNYA_ACCESS_TOKENS, PAYDUNYA_STORE_INFOS, ALLOWED_HOSTS
import paydunya
import socket   


# Create your views here.
#View for performing payments via Paydunya PAR API (redirection to paydunya)
@csrf_exempt
def payViaPaydunyaParAPI(request):
    if request.method == "POST":
        data = JSONParser().parse(request)
        if data['total_amount'] > 0:
            print('amount got!')
            #preparing to use paydunya PAR API
            #Activate test mode
            paydunya.debug = True
            #Setting keys
            paydunya.api_keys = PAYDUNYA_ACCESS_TOKENS 
            store = paydunya.Store(name=PAYDUNYA_STORE_INFOS['name'], logo_url=PAYDUNYA_STORE_INFOS['logo_url']
                                   , tagline=PAYDUNYA_STORE_INFOS['tagline'])
            #facturation
            invoice = paydunya.Invoice(store)
            #confirmation sur nos serveurs à travers une notification de paiement
            hostname=socket.gethostname()   
            IPAddr=socket.gethostbyname(hostname)   
            print("Your Computer Name is:"+hostname)   
            print("Your Computer IP Address is:"+IPAddr)
            if not(IPAddr in ALLOWED_HOSTS):
                ALLOWED_HOSTS.append(IPAddr)
            #invoice.callback_url = "http://"+IPAddr+":8000/paydunya/IPN/"
            invoice.total_amount = data['total_amount']
            invoice.description = "Soutien d'un montant de "+str(invoice.total_amount)+" FCFA pour Ecolux!"


            successful, response = invoice.create()
            if successful:
              return JsonResponse(response
                                  , status=HTTP_200_OK, safe=False)
            return JsonResponse(response
                                  , status=HTTP_400_BAD_REQUEST, safe=False)

# View for getting Instant Payment Notifications from Paydunya Server
@csrf_exempt
def paydunyaIPNView(request):
    if request.method == 'POST':
        data = JSONParser().parse(request)
        #test if the request coming from PAYDUNYA
        if data['data']['hash'] == hashlib.sha512(PAYDUNYA_ACCESS_TOKENS['PAYDUNYA-MASTER-KEY'].encode('utf-8')).hexdigest():
            print("This request comes from PAYDUNYA!")
            #restructure the JSON data to match the model structure 
            object = {
                "response_code" : data['data']['response_code'],
                "response_text" : data['data']['response_text'],
                "token" : data['data']['invoice']['token'],
                "client_phone" : data['data']['customer']['phone'],
                "client_name" : data['data']['customer']['name'],
                "client_mail" : data['data']['customer']['email'],
                "total_amount" : data['data']['invoice']['total_amount'],
                "mode_prod" : data['data']['mode'],
                "receipt_url" : data['data']['receipt_url']
            } 
            #deserialize JSON to a model Instance
            serializer = PaydunyaPaymentSerializer(data=object)
            if serializer.is_valid():
                serializer.save()
                print("The IPN has been successfully saved!")
                return JsonResponse(serializer.data, status=201)
            return JsonResponse(serializer.errors, status=400)
        else:
            print("This request doesn't come from PAYDUNYA!")
        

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
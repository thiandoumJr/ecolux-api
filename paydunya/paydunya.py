
import paydunya
#from paydunya import InvoiceItem, Store


PAYDUNYA_ACCESS_TOKENS = {
  'PAYDUNYA-MASTER-KEY': "PzBPS8iT-8Lst-EKru-ERUT-Qn4ouCxJqisQ",
  'PAYDUNYA-PRIVATE-KEY': "test_private_ofIMIq6aJq4zQThCIzYYI87cOqv",
  'PAYDUNYA-TOKEN': "lH3SWnaBXYpckDptmQOr"
}

# Activer le mode 'test'. Le debug est à False par défaut
paydunya.debug = True

# Configurer les clés d'API
paydunya.api_keys = PAYDUNYA_ACCESS_TOKENS


# Configuration des informations de votre service/entreprise
infos = {
  'name': "Ecolux", # Seul le nom est requis
  'tagline': "Ecolux, pour vous servir!",
  'postal_address': "",
  'phone_number': "774967072",
  'website_url': "",
  'logo_url': ""
}

#store = Store(**infos)


#paydunya.invoice.callback_url = "http://www.ma-super-boutique.com/fichier_de_reception_des_données_de_facturation"

from .models import ProfilProfesseur, Etablissement, Cours
from .serializers import ProfilProfesseurSerializer, EtablissementSerializer, CoursSerializer
from rest_framework import viewsets

# Create your views here.
class EtablissementViewSet(viewsets.ModelViewSet):
    queryset = Etablissement.objects.all()
    serializer_class = EtablissementSerializer
  
class ProfilProfesseurViewSet(viewsets.ModelViewSet):
    queryset = ProfilProfesseur.objects.all()
    serializer_class = ProfilProfesseurSerializer
    
class CoursViewSet(viewsets.ModelViewSet):
    queryset = Cours.objects.all()
    serializer_class = CoursSerializer
      
    
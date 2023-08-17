from .models import ProfilProfesseur, Photo
from .serializers import ProfilProfesseurSerializer, PhotoSerializer
from rest_framework import generics

# Create your views here.

class ProfilProfesseurList(generics.ListCreateAPIView):
  queryset = ProfilProfesseur.objects.all()
  serializer_class = ProfilProfesseurSerializer

class ProfilProfesseurDetail(generics.RetrieveUpdateDestroyAPIView):
  queryset = ProfilProfesseur.objects.all()
  serializer_class = ProfilProfesseurSerializer
  
class PhotoList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Photo.objects.all()
  serializer_class = PhotoSerializer


class PhotoDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Photo.objects.all()
  serializer_class = PhotoSerializer
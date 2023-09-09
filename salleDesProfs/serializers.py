from .models import ProfilProfesseur, Photo
from rest_framework import serializers

class ProfilProfesseurSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = ProfilProfesseur

class PhotoSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Photo
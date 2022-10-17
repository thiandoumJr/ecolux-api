from rest_framework import serializers
from .models import Chapitre, Classe, Exo, Question, SousQuestion, TypeSquelette, Matiere, Auteur, Livre, MaisonEdition
    
class AuteurSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Auteur
    
class MatiereSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Matiere
    
class TypeSqueletteSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = TypeSquelette
      
class ClasseSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Classe
    
class MaisonEditionSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = MaisonEdition


class SousQuestionSerializer(serializers.ModelSerializer):  
  class Meta:
    model = SousQuestion
    fields = '__all__'       

        
class QuestionSerializer(serializers.ModelSerializer):
  sous_questions = SousQuestionSerializer(read_only=True, many=True)
  class Meta:
    model = Question
    fields = '__all__'

class ExoSerializer(serializers.ModelSerializer):
  questions = QuestionSerializer(read_only=True, many=True)
  class Meta:
    model = Exo
    fields = '__all__'

class ChapitreSerializer(serializers.ModelSerializer):
  exos = ExoSerializer(read_only=True, many=True)
  class Meta:
    model = Chapitre
    fields = '__all__'
    
class LivreSerializer(serializers.ModelSerializer):
    chapitres = ChapitreSerializer(read_only=True, many=True)
    classes = ClasseSerializer(read_only=True, many=True)
    matieres = MatiereSerializer(read_only=True, many=True)
    maison_edition = MaisonEditionSerializer(read_only=True, many=False)

    class Meta:
      model = Livre
      fields = '__all__'
      

    

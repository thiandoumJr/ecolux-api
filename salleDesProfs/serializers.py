from .models import ProfilProfesseur, Cours, Etablissement
from rest_framework import serializers

# class ProfilProfesseurSerializer(serializers.ModelSerializer):
#   class Meta:
#     fields = '__all__'
#     model = ProfilProfesseur

# class PhotoSerializer(serializers.ModelSerializer):
#   class Meta:
#     fields = '__all__'
#     model = Photo
    
# class CategorieSerializer(serializers.ModelSerializer):
#   class Meta:
#     fields = '__all__'
#     model = Categorie
    
# class MatiereSerializer(serializers.ModelSerializer):
#   class Meta:
#     fields = '__all__'
#     model = Matiere
class CoursSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Cours
    
class EtablissementSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Etablissement
    
class ProfilProfesseurSerializer(serializers.ModelSerializer):
  # categories = CategorieSerializer(label='categories', many=True, required=False)
  #matieres = MatiereSerializer(label='matieres', many=True, required=False)
  # #categories = serializers.SlugRelatedField(many=True, slug_field='categories', queryset = ProfilProfesseur.objects.all())
 
  def create(self, validated_data):
        # categories = validated_data.pop('categories')
        # matieres = validated_data.pop('matieres')
        prof = ProfilProfesseur.objects.create( **validated_data)

        # for categorie in categories:
        #   new_categ = Categorie.objects.create(**categorie);
        #   prof.categories.add(new_categ)

        # for matiere in matieres:
        #   new_mat = Matiere.objects.create(**matiere);
        #   prof.matieres.add(new_mat)

        prof.save()
        return prof

        
  def update(self, instance, validated_data):      
        # categories = validated_data.pop('categories')
        # matieres = validated_data.pop('matieres')
        prof = ProfilProfesseur.objects.create( **validated_data)

        # for categorie in categories:
        #   new_categ = Categorie.objects.create(**categorie);
        #   prof.categories.add(new_categ)

        # for matiere in matieres:
        #   new_mat = Matiere.objects.create(**matiere);
        #   prof.matieres.add(new_mat)

        prof.save()
        return prof
      
  class Meta:
        model = ProfilProfesseur
        fields = '__all__'
        depth = 1

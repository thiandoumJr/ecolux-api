
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import (Chapitre, Notation, Utilisateur, Photo, Categorie, Branche, Propos_Correction, Classe, Exo, Matiere, 
                     Livre, Statut, Niveau)


class NiveauSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Niveau

class StatutSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Statut


class BrancheSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Branche


class PhotoSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Photo
    
class CategorieSerializer(serializers.ModelSerializer):
  def create(self, validated_data):
    return Categorie.objects.create(**validated_data)
  
  def update(self, instance, validated_data):
    instance.rang = validated_data.get('rang', instance.rang)
    instance.nom = validated_data.get('nom', instance.nom)
    instance.description = validated_data.get('description', instance.description)
 
    instance.save()
    return instance
  
  class Meta:
    fields = '__all__'
    model = Categorie
    
class MatiereSerializer(serializers.ModelSerializer):
  #categorie = CategorieSerializer(many=False)
  
  def create(self, validated_data):
    return Matiere.objects.create(**validated_data)
  
  def update(self, instance, validated_data):
    # categorie_data = validated_data.pop('categorie')
    # new_categ = Categorie.objects.create(**categorie_data);
    
    instance.categorie = validated_data.get('categorie', instance.categorie)        
    instance.rang = validated_data.get('rang', instance.rang)
    instance.photo = validated_data.get('photo', instance.photo)
    instance.nom = validated_data.get('nom', instance.nom)
    instance.aliases = validated_data.get('aliases', instance.aliases)
    instance.description = validated_data.get('description', instance.description)
 
    instance.save()
    return instance

  class Meta:
    fields = '__all__'
    model = Matiere


class UtilisateurSerializer(serializers.ModelSerializer):
  matieres = MatiereSerializer(label='matieres', many=True, required=False)

  class Meta:
    fields = '__all__'
    model = Utilisateur

  def create(self, validated_data):
    return Utilisateur.objects.create_user(**validated_data)
  
  def update(self, instance, validated_data):
    matieres = validated_data.pop('matieres')
    for matiere in matieres:
      new_mat = Matiere.objects.create(**matiere);
      #categ = new_mat.pop(new_mat__categorie)
      #new_mat.add(categ)
      instance.matieres.add(new_mat)

    instance.tel = validated_data.get('tel', instance.tel)
    instance.statut = validated_data.get('statut', instance.statut)
    instance.branche = validated_data.get('branche', instance.branche)
    instance.classe = validated_data.get('classe', instance.classe)
    instance.niveau = validated_data.get('niveau', instance.niveau)
    instance.photo = validated_data.get('photo', instance.photo)
    instance.first_name = validated_data.get('first_name', instance.first_name)
    instance.last_name = validated_data.get('last_name', instance.last_name)
    instance.coordonnees_gps = validated_data.get('coordonnees_gps', instance.coordonnees_gps)
    instance.indicatif = validated_data.get('indicatif', instance.indicatif)
    instance.mode_discret = validated_data.get('mode_discret', instance.mode_discret)
    instance.infos_basic_updated_at = validated_data.get('infos_basic_updated_at', instance.infos_basic_updated_at)
    instance.nb_propositions = validated_data.get('nb_propositions', instance.nb_propositions)
    instance.nb_corrections = validated_data.get('nb_corrections', instance.nb_corrections)
    instance.note = validated_data.get('note', instance.note)
    instance.lisibilite = validated_data.get('lisibilite', instance.lisibilite)
    instance.explication = validated_data.get('explication', instance.explication)
    instance.score_classement = validated_data.get('score_classement', instance.score_classement)
    instance.tendance = validated_data.get('tendance', instance.tendance)
    if(validated_data.get('password')):
      instance.set_password(validated_data.get('password'))
    instance.save()
    return instance

class NotationSerializer(serializers.ModelSerializer):
    Utilisateur = UtilisateurSerializer(read_only=True, many=False)

    class Meta:
      model = Notation
      fields = '__all__'


class CorrectionSerializer(serializers.ModelSerializer):
  notations = NotationSerializer(read_only=True, many=True)
  photos = PhotoSerializer(read_only=True, many=True)
  utilisateur = UtilisateurSerializer(read_only=True, many=False)

  class Meta:
    fields = '__all__'
    model = Propos_Correction


class ClasseSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Classe


class ExoSerializer(serializers.ModelSerializer):
  #questions = QuestionSerializer(read_only=True, many=True)
  corrections = CorrectionSerializer(read_only=True, many=True)
  #Utilisateurs = UtilisateurSerializer(read_only=True, many=True)

  class Meta:
    model = Exo
    fields = '__all__'


class ChapitreSerializer(serializers.ModelSerializer):
  exos = ExoSerializer(read_only=True, many=True)
  #corrections = CorrectionSerializer(read_only=True, many=True)

  class Meta:
    model = Chapitre
    fields = '__all__'


class LivreSerializer(serializers.ModelSerializer):
    chapitres = ChapitreSerializer(label='chapitres', many=True, required=False)
    #classes = ClasseSerializer(label='classes', many=True, required=False)
    #matieres = MatiereSerializer(label='matieres', many=True, required=False)
    # Utilisateurs = UtilisateurSerializer(read_only=True, many=False)
    
    def validate(self, attrs):
     return attrs
    
    def update(self, instance, validated_data):      
      for chapitre in validated_data['chapitres']:
        new_chap = Chapitre.objects.create(**chapitre);
        instance.chapitres.add(new_chap)
        
      instance.save()
      return instance

    def create(self, validated_data):
      #chapitres = validated_data.pop('chapitres')
      #classes = validated_data.pop('classes')
      #matieres = validated_data.pop('matieres')
      
      livre = Livre.objects.create(**validated_data)
      
      # for chapitre in chapitres:
      #   new_chap = Chapitre.objects.create(**chapitre);
      #   livre.chapitres.add(new_chap)
        
      # for chapitre in matieres:
      #   new_chap = Matiere.objects.create(**chapitre);
      #   livre.matieres.add(new_chap)
        
      # for chapitre in classes:
      #   new_chap = Classe.objects.create(**chapitre);
      #   livre.classes.add(new_chap)

      livre.save()
      return livre
  
      

    class Meta:
      model = Livre
      fields = '__all__'
      # fields = (
      #   "id",
      #   "nom",
      #   "date_publication",
      #   "description",
      #   "est_corrige",
      #   "updated_at",
      #   "created_at",
      #   "chapitres",
      #   "aliases",
      #   "matieres",
      #   "classes",
      #   "auteurs",
      #   "maison_edition",
      #   "motif_rejet",
      #   "date_evaluation",
      #   "etat",
      #   "nbre_chapitres",
      #   "nbre_pages")


class LoginSerializer(serializers.Serializer):
    """
    This serializer defines two fields used for authentication: username and password.
    It will try to authenticate the user with username/password when validated.
    """
    username = serializers.CharField(
        label="Username",
        write_only=True
    )
    password = serializers.CharField(
        label="Password",
        # This will be used when the DRF browsable API is enabled
        style={'input_type': 'password'},
        trim_whitespace=False,
        write_only=True
    )

    def validate(self, attrs):
        # Take username and password from request
        username = attrs.get('username')
        password = attrs.get('password')

        if username and password:
            # Try to authenticate the user using Django auth framework.
            user = authenticate(request=self.context.get('request'),
                                username=username, password=password)
            if not user:
                # If we don't have a regular user, raise a ValidationError
                msg = 'Access denied: wrong username or password.'
                raise serializers.ValidationError(msg, code='authorization')
        else:
            msg = 'Both "username" and "password" are required.'
            raise serializers.ValidationError(msg, code='authorization')
        # We have a valid user, put it in the serializer's validated_data.
        # It will be used in the view.
        attrs['user'] = user
        return attrs


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
        ]


"""class RegisterSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        required=True,
        validators=[UniqueValidator(queryset=User.objects.all())]
    )

    password = serializers.CharField(
        write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('username', 'password', 'password2',
                  'first_name', 'last_name')
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {"password": "Les deux mot de passes ne matchent pas."})

        return attrs

    def create(self, validated_data):
        user = User.objects.create(
            username=validated_data['username'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name']
        )

        user.set_password(validated_data['password'])
        user.save()

        return user
"""
    

class PhotoSerializer(serializers.ModelSerializer):
  #corrections = CorrectionSerializer(read_only=True, many=True)

  class Meta:
    model = Photo
    fields = '__all__'

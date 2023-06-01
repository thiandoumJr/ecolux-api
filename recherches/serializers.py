
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Chapitre, Notation, Eleve, Photo, Categorie, Branche, Propos_Correction, Classe, Exo, Matiere, Livre


class BrancheSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Branche


class PhotoSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Photo


class CategorieSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Categorie


class EleveSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Eleve


class NotationSerializer(serializers.ModelSerializer):
    eleve = EleveSerializer(read_only=True, many=False)

    class Meta:
      model = Notation
      fields = '__all__'


class CorrectionSerializer(serializers.ModelSerializer):
  notations = NotationSerializer(read_only=True, many=True)
  photos = PhotoSerializer(read_only=True, many=True)
  eleve = EleveSerializer(read_only=True, many=False)

  class Meta:
    fields = '__all__'
    model = Propos_Correction


class MatiereSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Matiere


class ClasseSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Classe


class ExoSerializer(serializers.ModelSerializer):
  #questions = QuestionSerializer(read_only=True, many=True)
  corrections = CorrectionSerializer(read_only=True, many=True)
  #eleves = EleveSerializer(read_only=True, many=True)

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
    # eleves = EleveSerializer(read_only=True, many=False)
    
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
            'email',
            'first_name',
            'last_name',
        ]


class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
        required=True,
        validators=[UniqueValidator(queryset=User.objects.all())]
    )

    password = serializers.CharField(
        write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('username', 'password', 'password2',
                  'email', 'first_name', 'last_name')
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {"password": "Password fields didn't match."})

        return attrs

    def create(self, validated_data):
        user = User.objects.create(
            username=validated_data['username'],
            email=validated_data['email'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name']
        )

        user.set_password(validated_data['password'])
        user.save()

        return user


class PhotoSerializer(serializers.ModelSerializer):
  #corrections = CorrectionSerializer(read_only=True, many=True)

  class Meta:
    model = Photo
    fields = '__all__'

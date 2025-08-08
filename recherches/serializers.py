
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import (Vote, Utilisateur, PhotoSolution, PhotoDocument, Dossier, Categorie, Solution, Matiere, 
                     Livre, Statut, Niveau, ProfilEleve, Reputation, StoresLink, Pays, VARSolution,
                     PropositionLivre, Partie, Celebrity, EcoluxCompany,
                      PropositionEpreuve, Epreuve, TypeEpreuve, Ecole, PropositionEcole,
                      Localite, Document, ProfilProfesseur, GlobalData, ActForAll, z1_classement_apport_de_cahiers
                               , z1_classement_apport_de_docs, z1_classement_invitation_eleves, z1_classement_invitation_professeurs
                               , z1_classement_mise_en_contact_precieuse, z1_classement_partage_de_solution
                               , z1_classement_production_de_videos_scientifiques)


class PaysSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Pays


class PaysSerializer2(serializers.ModelSerializer):
  class Meta:
    exclude = ['created_at', 'updated_at']
    model = Pays



class NiveauSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Niveau


class NiveauSerializer2(serializers.ModelSerializer):
  # Field to get the IDs of child localities
  sous_niveaux = serializers.SerializerMethodField()
    
  class Meta:
    fields = ['id', 'nom', 'rang', 'niveau_parent', 'sous_niveaux']
    model = Niveau
    
  def get_sous_niveaux(self, obj):
    # Get only the IDs of child localities
    return list(Niveau.objects.filter(niveau_parent=obj).values_list('id', flat=True))


class NiveauSerializerTreeDownUp(serializers.ModelSerializer) : 
    niveau_parent = serializers.SerializerMethodField('get_niveau_parent_tree')
    def get_niveau_parent_tree(self, obj) :
        if(obj.niveau_parent) :
            return NiveauSerializerTreeDownUp(obj.niveau_parent).data
        else:
          return None
    
    class Meta:
      fields = '__all__'
      model = Niveau

    
class NiveauSerializerTreeUpDown(serializers.ModelSerializer) : 
    sous_niveaux = serializers.SerializerMethodField('get_sous_niveaux_tree')
    def get_sous_niveaux_tree(self, obj):
        indicatif = self.context.get('indicatif', None)
      
        if obj.sous_niveaux.exists():
            # Filter based on the extra parameter
            sous_niveaux_queryset = obj.sous_niveaux.all()
            if indicatif:
                sous_niveaux_queryset = sous_niveaux_queryset.filter(pays__indicatif__iexact=indicatif)
                #print(sous_niveaux_queryset)
            return NiveauSerializerTreeUpDown(sous_niveaux_queryset, many=True, context=self.context).data
        return None
    
    class Meta:
      fields = '__all__'
      model = Niveau



class TypeEpreuveSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = TypeEpreuve

class TypeEpreuveSerializerTreeUpDown(serializers.ModelSerializer) : 
    sous_types_epreuves = serializers.SerializerMethodField('get_sous_types_epreuves_tree')
    def get_sous_types_epreuves_tree(self, obj):
        #indicatif = self.context.get('indicatif', None)
      
        if obj.sous_types_epreuves.exists():
            # Filter based on the extra parameter
            sous_types_epreuves_queryset = obj.sous_types_epreuves.all()
            return TypeEpreuveSerializerTreeUpDown(sous_types_epreuves_queryset, many=True, context=self.context).data
        return None
    
    class Meta:
      fields = '__all__'
      model = TypeEpreuve


class TypeEpreuveSerializerTreeDownUp(serializers.ModelSerializer):
    type_epreuve_parent = serializers.SerializerMethodField('get_type_epreuve_parent_tree')
    def get_type_epreuve_parent_tree(self, obj) :
        if(obj.type_epreuve_parent) :
            return TypeEpreuveSerializerTreeDownUp(obj.type_epreuve_parent).data
        else:
          return None
    
    class Meta:
      fields = '__all__'
      model = TypeEpreuve


class LocaliteSerializer(serializers.ModelSerializer) :
    class Meta:
        fields = '__all__'
        model = Localite

class LocaliteSerializer2(serializers.ModelSerializer):
    # Field to get the IDs of child localities
    sous_localites = serializers.SerializerMethodField()
    
    class Meta:
        model = Localite
        fields = '__all__'
    
    def get_sous_localites(self, obj):
        # Get only the IDs of child localities
        return list(Localite.objects.filter(localite_parente=obj).values_list('id', flat=True))


class LocaliteSerializerTreeUpDown(serializers.ModelSerializer) : 
    sous_localites = serializers.SerializerMethodField('get_sous_localites_tree')
    def get_sous_localites_tree(self, obj):
        #indicatif = self.context.get('indicatif', None)
      
        if obj.sous_localites.exists():
            # Filter based on the extra parameter
            sous_localites_queryset = obj.sous_localites.all()
            return LocaliteSerializerTreeUpDown(sous_localites_queryset, many=True, context=self.context).data
        return None
    
    class Meta:
      fields = '__all__'
      model = Localite


class LocaliteSerializerTreeDownUp(serializers.ModelSerializer):
    localite_parente = serializers.SerializerMethodField('get_localite_parente_tree')
    def get_localite_parente_tree(self, obj) :
        if(obj.localite_parente) :
            return LocaliteSerializerTreeDownUp(obj.localite_parente).data
        else:
          return None
    
    class Meta:
      fields = '__all__'
      model = Localite


class PartieSerializer(serializers.ModelSerializer):
    class Meta:
      model = Partie
      fields = '__all__'


class PartieSerializerTreeUpDown(serializers.ModelSerializer) : 
    sous_parties = serializers.SerializerMethodField('get_sous_parties_tree')
    def get_sous_parties_tree(self, obj):
        #indicatif = self.context.get('indicatif', None)
      
        if obj.sous_parties.exists():
            # Filter based on the extra parameter
            sous_parties_queryset = obj.sous_parties.all()
            return PartieSerializerTreeUpDown(sous_parties_queryset, many=True, context=self.context).data
        return None
    
    class Meta:
      fields = '__all__'
      model = Partie


class PartieSerializerTreeDownUp(serializers.ModelSerializer):
    partie_parente = serializers.SerializerMethodField('get_partie_parente_tree')
    def get_partie_parente_tree(self, obj) :
        if(obj.partie_parente) :
            return PartieSerializerTreeDownUp(obj.partie_parente).data
        else:
          return None
    
    class Meta:
      fields = '__all__'
      model = Partie


class DocumentSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Document



class CategorieSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Categorie

class CategorieSerializer2(serializers.ModelSerializer):
  class Meta:
    exclude = ['description', 'created_at', 'updated_at']
    model = Categorie


class MatiereSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Matiere

class MatiereSerializer2(serializers.ModelSerializer):
  class Meta:
    exclude = ['description', 'created_at', 'updated_at']
    model = Matiere



class PropositionEcoleSerializer(serializers.ModelSerializer) :
    localite = LocaliteSerializer(label='localite', many=False, read_only=True)
    class Meta:
        model = PropositionEcole
        fields = '__all__'


class PropositionEcoleSerializer2(serializers.ModelSerializer) :
    class Meta:
        model = PropositionEcole
        fields = '__all__'





class EcoleSerializer(serializers.ModelSerializer) :
    localite = LocaliteSerializer(label='localite', many=False, read_only=True)
    class Meta:
        model = Ecole
        fields = '__all__'


class EcoleSerializer2(serializers.ModelSerializer) :
    class Meta:
        model = Ecole
        fields = '__all__'
        




class StatutSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Statut

class StatutSerializer2(serializers.ModelSerializer):
  class Meta:
    exclude = ['created_at', 'updated_at']
    model = Statut


class PhotoSolutionSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = PhotoSolution

class PhotoDocumentSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = PhotoDocument  



class ProfilEleveSerializer(serializers.ModelSerializer):
  niveau = NiveauSerializer(label='niveau', many=False, read_only=True)
  authorizations = MatiereSerializer(label='authorizations', many=True, read_only=True)
  ecole = EcoleSerializer(label='ecole', many=False, read_only=True)
  

  class Meta:
    fields = '__all__'
    model = ProfilEleve


class ProfilEleveSerializer2(serializers.ModelSerializer):
  niveau = NiveauSerializer2(label='niveau', many=False, read_only=True)
  authorizations = MatiereSerializer2(label='authorizations', many=True, read_only=True)
  ecole = EcoleSerializer2(label='ecole', many=False, read_only=True)
  # reputations = 

  class Meta:
    exclude = ['created_at', 'updated_at']
    model = ProfilEleve


class ReputationSerializer(serializers.ModelSerializer):
  class Meta:
    fields = '__all__'
    model = Reputation


class ProfilProfesseurSerializer(serializers.ModelSerializer):
        pays = PaysSerializer(label='pays', many=False, read_only=True)
        localite = LocaliteSerializer(label='localite', many=False, read_only=True)
        niveaux_enseignes = NiveauSerializer(label='niveaux_enseignes', many=True, read_only=True)
        matieres_enseignees = MatiereSerializer(label='matieres_enseignees', many=True, read_only=True)

        class Meta:
            fields = '__all__'
            model = ProfilProfesseur


class ProfilProfesseurSerializer2(serializers.ModelSerializer):
        pays = PaysSerializer2(label='pays', many=False, read_only=True)
        localite = LocaliteSerializer2(label='localite', many=False, read_only=True)
        niveaux_enseignes = NiveauSerializer2(label='niveaux_enseignes', many=True, read_only=True)
        matieres_enseignees = MatiereSerializer2(label='matieres_enseignees', many=True, read_only=True)

        class Meta:
            exclude = ['created_at', 'updated_at', 'date_naissance', 'lieu_naissance'
                       , 'sexe', 'nin', 'photo_identifiee', 'annees_d_experience', 'references']
            model = ProfilProfesseur


class UtilisateurSerializer(serializers.ModelSerializer):
  eleve = ProfilEleveSerializer2(read_only=True, many=False)
  professeur = ProfilProfesseurSerializer2(read_only=True, many=False)
  statut = StatutSerializer2(read_only=True, many=False)
  pays = PaysSerializer(read_only=True, many=False)
  
  class Meta:
    fields = '__all__'
    model = Utilisateur

  """
  def create(self, validated_data):
    return Utilisateur.objects.create_user(**validated_data)
  
  def update(self, instance, validated_data):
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
    return instance"""


class UtilisateurSerializer2(serializers.ModelSerializer):
  eleve = ProfilEleveSerializer2(read_only=True, many=False)
  class Meta:
    fields = ['id', 'photo', 'first_name', 'last_name', 'username', 'eleve', 'professeur']#, 'mode_discret', 'nb_solutions', 'score', 'tendance']
    model = Utilisateur


class UtilisateurSerializer3(serializers.ModelSerializer):
  class Meta:
    fields = ['id', 'photo', 'first_name', 'last_name']
    model = Utilisateur

class VoteSerializer(serializers.ModelSerializer):
    utilisateur = UtilisateurSerializer(read_only=True, many=False)

    class Meta:
      model = Vote
      fields = '__all__'


class VoteSerializer2(serializers.ModelSerializer):
    class Meta:
      model = Vote
      fields = '__all__'




class SolutionSerializer2(serializers.ModelSerializer):
  utilisateur = UtilisateurSerializer2(label='utilisateur', read_only=True, many=False)

  class Meta:
    fields = '__all__'
    model = Solution 
 


class SolutionSerializer(serializers.ModelSerializer):
  votes = VoteSerializer(read_only=True, many=True)
  photos = PhotoSolutionSerializer(read_only=True, many=True)
  utilisateur = UtilisateurSerializer(label='utilisateur', read_only=True, many=False)
  #exo = ExoSerializer(label='exo', read_only=False, many=False)
  
  class Meta:
    fields = '__all__'
    model = Solution


        
class DossierSerializer(serializers.ModelSerializer):  
  class Meta:
    fields = '__all__'
    model = Dossier



class LivreSerializer(serializers.ModelSerializer):
    niveaux = NiveauSerializerTreeDownUp(label='niveaux', many=True, read_only=True, required=False)
    matieres = MatiereSerializer(label='matieres', many=True, read_only=True, required=False)
    
    
    def validate(self, attrs):
     return attrs
    
    #def update(self, instance, validated_data):      
    # return instance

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
    

class LivreSerializer2(serializers.ModelSerializer):
    
    class Meta:
      model = Livre
      fields = '__all__'



class EpreuveSerializer(serializers.ModelSerializer):
    niveaux = NiveauSerializer(label='niveaux', many=True, read_only=True)
    ecole = EcoleSerializer(label='ecole', many=False, read_only=True)
    matieres = MatiereSerializer(label='matieres', many=True, read_only=True)
    type_epreuve = TypeEpreuveSerializer(label='type_epreuve', many=False, read_only=True)
    documents = DocumentSerializer(label='documents', many=True, read_only=True)
        
    class Meta :
        model = Epreuve
        fields = '__all__'


class PropositionEpreuveSerializer(serializers.ModelSerializer):
    
    class Meta:
      model = PropositionEpreuve
      fields = '__all__'


class PropositionEpreuveSerializer2(serializers.ModelSerializer) :
    niveaux = NiveauSerializer(label='niveaux', many=True, read_only=True)
    ecole = EcoleSerializer(label='ecole', many=False, read_only=True)
    matieres = MatiereSerializer(label='matieres', many=True, read_only=True)
    type_epreuve = TypeEpreuveSerializer(label='type_epreuve', many=False, read_only=True)
    documents = DocumentSerializer(label='documents', many=True, read_only=True)
        
    class Meta :
        model = Epreuve
        fields = '__all__'


class PropositionLivreSerializer(serializers.ModelSerializer):
    
    class Meta:
      model = PropositionLivre
      fields = '__all__'


class PropositionLivreSerializer2(serializers.ModelSerializer):
    
    class Meta:
      model = PropositionLivre
      fields = ['nom', 'nbre_pages', 'nbre_chapitres', 'est_corrige', 'phone_number_author']


class PartieSerializer2(serializers.ModelSerializer):
    epreuve = EpreuveSerializer(label='epreuve', read_only=True, many=False)
    livre = LivreSerializer(label='livre', read_only=True, many=False)
    
    class Meta:
      model = Partie
      fields = '__all__'


class PartieSerializer3(serializers.ModelSerializer):
    epreuve = EpreuveSerializer(label='epreuve', read_only=True, many=False)
    livre = LivreSerializer(label='livre', read_only=True, many=False)
    partie_parente = PartieSerializerTreeDownUp(label='partie_parente', read_only=True, many=False)
    
    class Meta:
      model = Partie
      fields = '__all__'

class SolutionSerializer3(serializers.ModelSerializer):
  photos = PhotoSolutionSerializer(label='photos', read_only=True, many=True)
  utilisateur = UtilisateurSerializer2(label='utilisateur', read_only=True, many=False)
  partie = PartieSerializer3(label='partie', read_only=False, many=False)
  
  class Meta:
    fields = ['id', 'photos', 'utilisateur', 'partie', 'created_at']
    model = Solution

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
    

class PhotoSolutionSerializer(serializers.ModelSerializer):
  
  class Meta:
    model = PhotoSolution
    fields = '__all__'


class VARSolutionSerializer(serializers.ModelSerializer):
  
  class Meta:
    model = VARSolution
    fields = '__all__'



class ActForAllSerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = ActForAll


class StoresLinkSerializer(serializers.ModelSerializer):
  class Meta:
    model = StoresLink
    fields = '__all__'

class CelebritySerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = Celebrity


class EcoluxCompanySerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = EcoluxCompany


class GlobalDataSerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = GlobalData


class z1_classement_apport_de_cahiers_serializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = z1_classement_apport_de_cahiers

class z1_classement_apport_de_docs_serializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = z1_classement_apport_de_docs


class z1_classement_partage_de_solution_serializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = z1_classement_partage_de_solution


class z1_classement_mise_en_contact_precieuse_serializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = z1_classement_mise_en_contact_precieuse


class z1_classement_invitation_eleves_serializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = z1_classement_invitation_eleves


class z1_classement_invitation_professeurs_serializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = z1_classement_invitation_professeurs


class z1_classement_production_de_videos_scientifiques_serializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = z1_classement_production_de_videos_scientifiques


        


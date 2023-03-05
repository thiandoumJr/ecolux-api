from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics
from .models import Chapitre, Notation, Branche, Classe, Categorie, Propos_Correction, Eleve, Ecole, Exo, MaisonEdition, Auteur, Livre, Matiere, Question, SousQuestion, TypeSquelette
from .serializers import (ChapitreSerializer, ClasseSerializer, ExoSerializer,
                          MaisonEditionSerializer,
                          LivreSerializer,
                          MatiereSerializer,
                          QuestionSerializer,
                          SousQuestionSerializer,
                          TypeSqueletteSerializer,
                          BrancheSerializer,
                          EleveSerializer,
                          CorrectionSerializer,
                          EcoleSerializer,
                          CategorieSerializer,
                          AuteurSerializer,
                          NotationSerializer)

# Create your views here.

# class LivreList(generics.ListCreateAPIView):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = Livre.objects.all()
#   serializer_class = LivreSerializer
#   filter_backends = [DjangoFilterBackend]
#   filterset_fields = ['nom']


# class LivreDetail(generics.RetrieveUpdateDestroyAPIView):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = Livre.objects.all()
#   serializer_class = LivreSerializer


# class MatiereViewSet(viewsets.ModelViewSet):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = Matiere.objects.all()
#   serializer_class = MatiereSerializer
#   filter_backends = [DjangoFilterBackend]
#   filterset_fields = ['nom']


# class MaisonEditionViewSet(viewsets.ModelViewSet):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = MaisonEdition.objects.all()
#   serializer_class = MaisonEditionSerializer
#   filter_backends = [DjangoFilterBackend]
#   filterset_fields = ['nom']


# class AuteurViewSet(viewsets.ModelViewSet):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = Auteur.objects.all()
#   serializer_class = AuteurSerializer


# class TypeSqueletteViewSet(viewsets.ModelViewSet):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = TypeSquelette.objects.all()
#   serializer_class = TypeSqueletteSerializer


# class LivreViewSet(viewsets.ModelViewSet):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = Livre.objects.all()
#   serializer_class = LivreSerializer
#   filter_backends = [DjangoFilterBackend]
#   filterset_fields = ['nom']
#   lookup_field = "slug"


# class ChapitreViewSet(viewsets.ModelViewSet):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = Chapitre.objects.all()
#   serializer_class = ChapitreSerializer


# class QuestionViewSet(viewsets.ModelViewSet):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = Question.objects.all()
#   serializer_class = QuestionSerializer


# class SousQuestionViewSet(viewsets.ModelViewSet):
#   # permission_classes = (IsAuthorOrReadOnly,) # new
#   queryset = SousQuestion.objects.all()
#   serializer_class = SousQuestionSerializer


class MatiereList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Matiere.objects.all()
  serializer_class = MatiereSerializer
  filter_backends = [DjangoFilterBackend]
  filterset_fields = ['nom']


class MatiereDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Matiere.objects.all()
  serializer_class = MatiereSerializer


class MaisonEditionList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = MaisonEdition.objects.all()
  serializer_class = MaisonEditionSerializer
  filter_backends = [DjangoFilterBackend]
  filterset_fields = ['nom']


class MaisonEditionDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = MaisonEdition.objects.all()
  serializer_class = MaisonEditionSerializer


class AuteurList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Auteur.objects.all()
  serializer_class = AuteurSerializer


class AuteurDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Auteur.objects.all()
  serializer_class = AuteurSerializer


class ClasseList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Classe.objects.all()
  serializer_class = ClasseSerializer

  search_fields = (
      '^nom', '^aliases')

  ordering_fields = (
      'nom')


class ClasseDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Classe.objects.all()
  serializer_class = ClasseSerializer


class TypeSqueletteList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = TypeSquelette.objects.all()
  serializer_class = TypeSqueletteSerializer


class TypeSqueletteDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = TypeSquelette.objects.all()
  serializer_class = TypeSqueletteSerializer


class LivreList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Livre.objects.all()
  serializer_class = LivreSerializer
  # filter_backends = [DjangoFilterBackend]
  # filterset_fields = ['nom', 'aliases']

  search_fields = (
      '^nom', '^aliases', '^chapitres__titre', '^classes__nom'
  )
  ordering_fields = (
      'nom')


class LivreDetail(generics.RetrieveUpdateDestroyAPIView):

  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Livre.objects.all()
  serializer_class = LivreSerializer


class ChapitreList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Chapitre.objects.all()
  serializer_class = ChapitreSerializer
  search_fields = (
      '^titre',
  )
  ordering_fields = (
      'titre')


class ChapitreDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new

  queryset = Chapitre.objects.all()
  serializer_class = ChapitreSerializer


class QuestionList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Question.objects.all()
  serializer_class = QuestionSerializer


class QuestionDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Question.objects.all()
  serializer_class = QuestionSerializer


class SousQuestionList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = SousQuestion.objects.all()
  serializer_class = SousQuestionSerializer


class SousQuestionDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = SousQuestion.objects.all()
  serializer_class = SousQuestionSerializer


class ExoList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Exo.objects.all()
  serializer_class = ExoSerializer


class ExoDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Exo.objects.all()
  serializer_class = ExoSerializer


class BrancheList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Branche.objects.all()
  serializer_class = BrancheSerializer


class BrancheDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Branche.objects.all()
  serializer_class = BrancheSerializer


class EleveList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Eleve.objects.all()
  serializer_class = EleveSerializer


class EleveDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Eleve.objects.all()
  serializer_class = EleveSerializer


class EcoleList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Ecole.objects.all()
  serializer_class = EcoleSerializer


class EcoleDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Ecole.objects.all()
  serializer_class = EcoleSerializer


class CategorieList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Categorie.objects.all()
  serializer_class = CategorieSerializer


class CategorieDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Categorie.objects.all()
  serializer_class = CategorieSerializer


class CorrectionList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Propos_Correction.objects.all()
  serializer_class = CorrectionSerializer


class CorrectionDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Propos_Correction.objects.all()
  serializer_class = CorrectionSerializer


class NotationList(generics.ListCreateAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Notation.objects.all()
  serializer_class = NotationSerializer


class NotationDetail(generics.RetrieveUpdateDestroyAPIView):
  # permission_classes = (IsAuthorOrReadOnly,) # new
  queryset = Notation.objects.all()
  serializer_class = NotationSerializer

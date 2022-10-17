from django.urls import path
from recherches.models import SousQuestion
from recherches.views import AuteurDetail, AuteurList, ChapitreDetail, ChapitreList, ClasseDetail, ClasseList, ExoDetail, ExoList, LivreDetail, LivreList, MaisonEditionDetail, MaisonEditionList, MatiereDetail, MatiereList, QuestionDetail, QuestionList, SousQuestionDetail, SousQuestionList, TypeSqueletteDetail, TypeSqueletteList
# router = SimpleRouter()
# router.register("chapitres", ChapitreViewSet, basename="chapitres")
urlpatterns = [

    path("livres/", LivreList.as_view(), name="livre_list"),
    path("livres/<int:pk>/", LivreDetail.as_view(), name="livre_detail"),
    path("livres/<int:pk>/<int:pk1>/",
         ChapitreList.as_view(), name="chapitre_list"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/",
         ChapitreDetail.as_view(), name="chapitre_detail"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/",
         ExoList.as_view(), name="exo_list"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/",
         ExoDetail.as_view(), name="exo_detail"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/<int:pk5>/",
         QuestionList.as_view(), name="question_list"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/<int:pk5>/<int:pk6>/",
         QuestionDetail.as_view(), name="question_detail"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/<int:pk5>/<int:pk6>/<int:pk7>/",
         SousQuestionList.as_view(), name="sous_question_list"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/<int:pk5>/<int:pk6>/<int:pk7>/<int:pk8>/",
         SousQuestionDetail.as_view(), name="sous_question_detail"),
    
    path("matieres/<int:pk>/", MatiereDetail.as_view(), name="matiere_detail"),
    path("matieres/", MatiereList.as_view(), name="matiere_list"),

    path("auteurs/<int:pk>/", AuteurDetail.as_view(), name="auteur_detail"),
    path("auteurs/", AuteurList.as_view(), name="auteur_list"),
    
     path("classes/<int:pk>/", ClasseDetail.as_view(), name="classe_detail"),
     path("classes/", ClasseList.as_view(), name="classe_list"),
     
     path("chapitres/<int:pk>/", ChapitreDetail.as_view(), name="chapitre_detail"),
     path("chapitres/", ChapitreList.as_view(), name="chapitre_list"),

    path("type_squelettes/<int:pk>/", TypeSqueletteDetail.as_view(),
         name="type_squelette_detail"),
    path("type_squelettes/", TypeSqueletteList.as_view(),
         name="type_squelette_list"),

    path("maison_editions/<int:pk>/", MaisonEditionDetail.as_view(),
         name="maison_edition_detail"),
    path("maison_editions/", MaisonEditionList.as_view(),
         name="maison_edition_list"),

    # path("livres/", LivreListView.as_view(), name="livres"),
    # path("livres/<slug:slug>/", LivreItemView.as_view(), name="livre_item"),
    # path("livres/<slug:slug>/<slug:slugChap>/", ChapitreListView.as_view(), name="livre_item"),
    #     # path("chapitres/", ChapitreListView.as_view(), name="store_home"),
    #     # path("chapitres/<slug:slug>/", ChapitreDetail.as_view(), name="chapitre"),
]

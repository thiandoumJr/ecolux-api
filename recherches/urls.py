from django.urls import path
from recherches.views import (ImagePDFView, PhotoDetail, PhotoList, NotationDetail, NotationList, BrancheDetail, BrancheList, 
                              UtilisateurDetail, UtilisateurList, CategorieDetail, CategorieList, SolutionDetail, SolutionList, 
                              ChapitreDetail, ChapitreList, ClasseDetail, ClasseList, ExoDetail, ExoList, LivreDetail, LivreList,
                              MatiereDetail, MatiereList, EverythingRelatedToStatus, IsExistingPhoneNumber, GetAllBooksWithRelatives, 
                              GetBookWithRelatives, GetExoWithSolutionsFromChapter, GetAllClassesAndMatieres,NiveauDetail, NiveauList, 
                              Book)
# router = SimpleRouter()
# router.register("chapitres", ChapitreViewSet, basename="chapitres")
urlpatterns = [

    path("livres/", GetAllBooksWithRelatives.as_view(), name="livre_list"),
    path("livres/add/", Book.as_view(), name="livre_add"),
    path("livres/add/<int:pk>/", Book.as_view(), name="livre_add_cover"),
    path("livres-2/", LivreList.as_view(), name="livre_list_2"),
    path("livres/<int:pk>/", GetBookWithRelatives.as_view(), name="livre_detail"),
    path("livres-2/<int:pk>/", LivreDetail.as_view(), name="livre_detail_2"),
    path("livres/<int:pk>/<int:pk1>/",
         ChapitreDetail.as_view(), name="chapitre_detail"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/",
         ExoDetail.as_view(), name="exo_detail"),

    #     path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/<int:pk5>/<int:pk6>/<int:pk7>/",
    #          SousQuestionList.as_view(), name="sous_question_list"),
    #     path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/<int:pk5>/<int:pk6>/<int:pk7>/<int:pk8>/",
    #          SousQuestionDetail.as_view(), name="sous_question_detail"),

    path("matieres/<int:pk>/", MatiereDetail.as_view(), name="matiere_detail"),
    path("matieres/", MatiereList.as_view(), name="matiere_list"),

    path("classes/<int:pk>/", ClasseDetail.as_view(), name="classe_detail"),
    path("classes/", ClasseList.as_view(), name="classe_list"),
    path("classes-matieres/", GetAllClassesAndMatieres.as_view(), name="classe_matiere_list"),

    path("chapitres/<int:pk>/", ChapitreDetail.as_view(), name="chapitre_detail"),
    path("chapitres/", ChapitreList.as_view(), name="chapitre_list"),
    path("exos/", GetExoWithSolutionsFromChapter.as_view(), name="exo_detail"),
    path("solutions/<int:pk>/", SolutionDetail.as_view(),
         name="solution_detail"),
    path("solutions/", SolutionList.as_view(), name="solution_list"),

    path("categories/<int:pk>/", CategorieDetail.as_view(), name="categorie_detail"),
    path("categories/", CategorieList.as_view(), name="categorie_list"),

    path("notations/<int:pk>/", NotationDetail.as_view(), name="notation_detail"),
    path("notations/", NotationList.as_view(), name="notation_list"),

    path("photos/<int:pk>/", PhotoDetail.as_view(), name="photo_detail"),
    path("photos/", PhotoList.as_view(), name="photo_list"),

    path("utilisateurs/<int:pk>/", UtilisateurDetail.as_view(), name="Utilisateur_detail"),
    path("utilisateurs/", UtilisateurList.as_view(), name="Utilisateur_list"),
    path('utilisateurs/exists/<str:tel>/', IsExistingPhoneNumber.as_view(), name='is_existing_phone_number'),

    path("branches/<int:pk>/", BrancheDetail.as_view(), name="branche_detail"),
    path("branches/", BrancheList.as_view(), name="branche_list"),

    path("niveaux/<int:pk>/", NiveauDetail.as_view(), name="niveau_detail"),
    path("niveaux/", NiveauList.as_view(), name="niveau_list"),

    # path('pdf/', generate_pdf, name='generate_pdf'),
    path('solutions/<int:pk>/pdf/',
         ImagePDFView.as_view(), name='generate_pdf1'),
    # path("livres/", LivreListView.as_view(), name="livres"),
    # path("livres/<slug:slug>/", LivreItemView.as_view(), name="livre_item"),
    # path("livres/<slug:slug>/<slug:slugChap>/", ChapitreListView.as_view(), name="livre_item"),
    #     # path("chapitres/", ChapitreListView.as_view(), name="store_home"),
    #     # path("chapitres/<slug:slug>/", ChapitreDetail.as_view(), name="chapitre"),

    path("statuts/tout", EverythingRelatedToStatus.as_view(), name="statuts_everything"),
]

from django.urls import path
from recherches.views import (ImagePDFView, BrancheDetail, BrancheList, 
                              UtilisateurDetail, UtilisateurList, CategorieDetail, CategorieList,
                              ChapitreDetail, ChapitreList, ExoDetail, ExoList, LivreDetail, LivreList,
                              MatiereDetail, MatiereList, EverythingRelatedToStatus, IsExistingEmail, GetAllBooksWithRelatives, 
                              GetBookWithRelatives, GetExoWithSolutionsFromChapter, GetAllNiveauxAndMatieres, NiveauView, 
                              BookView, SolutionUploadView, PhotoSolutionView, VoteView, AlertView, VuesView,
                              DossierUploadView, DossierView, ProfilView, EmailView, StoresLinkView, UserView, RaccourciSolutionView,
                              GetAllVARSolutionsView, GetAllBookPropositionsWithRelatives, BookPropositionView)
# router = SimpleRouter()
# router.register("chapitres", ChapitreViewSet, basename="chapitres")
urlpatterns = [
    path("products/", GetAllVARSolutionsView.as_view(), name="var_solution"),
    path("solutions/VAR/", GetAllVARSolutionsView.as_view(), name="var_solution"),
    path("raccourciSolution/", RaccourciSolutionView.as_view(), name="raccourci_solution"),
    path("propositions-livres/", GetAllBookPropositionsWithRelatives.as_view(), name="propositions_livres_list"),
    path("propositions-livres/add/", BookPropositionView.as_view(), name="propositions_livres_add"), 
    path("propositions-livres/add/<int:pk>/", BookPropositionView.as_view(), name="propositions_livres_add_cover"),    
    path("livres/", GetAllBooksWithRelatives.as_view(), name="livre_list"),
    path("livres/add/", BookView.as_view(), name="livre_add"),
    path("livres/add/<int:pk>/", BookView.as_view(), name="livre_add_cover"),
    path("livres-2/", LivreList.as_view(), name="livre_list_2"),
    path("livres/<int:pk>/", GetBookWithRelatives.as_view(), name="livre_detail"),
    path("livres-2/<int:pk>/", LivreDetail.as_view(), name="livre_detail_2"),
    path("livres/<int:pk>/<int:pk1>/",
         ChapitreDetail.as_view(), name="chapitre_detail"),
    path("livres/<int:pk>/<int:pk1>/<int:pk2>/",
         ExoDetail.as_view(), name="exo_detail"),
    path("solutions/add/", SolutionUploadView.as_view(), name="solution_add"),
    path("solutions/add/<int:pk>/", SolutionUploadView.as_view(), name="solution_add_photos"),
    path("photosolution/", PhotoSolutionView.as_view(), name="photo_solution"),
    path("votes/", VoteView.as_view(), name="votes"),
    path("alertes/", AlertView.as_view(), name="alertes"),
    path("vues/", VuesView.as_view(), name="vues"),
    path("dossiers/", DossierView.as_view(), name="dossier_list"),
    path("dossiers/add/", DossierUploadView.as_view(), name="dossier_add"),
    path("dossiers/add/<int:pk>/", DossierUploadView.as_view(), name="dossier_add_photos"),
    path("profil/change/", ProfilView.as_view(), name="profil_change"),
    path("email/", EmailView.as_view(), name="email"),
    path("storesLink/", StoresLinkView.as_view(), name="stores_link"),
    path("user/delete/<int:pk>/", UserView.as_view(), name="user_delete"),
    #     path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/<int:pk5>/<int:pk6>/<int:pk7>/",
    #          SousQuestionList.as_view(), name="sous_question_list"),
    #     path("livres/<int:pk>/<int:pk1>/<int:pk2>/<int:pk3>/<int:pk4>/<int:pk5>/<int:pk6>/<int:pk7>/<int:pk8>/",
    #          SousQuestionDetail.as_view(), name="sous_question_detail"),

    path("matieres/<int:pk>/", MatiereDetail.as_view(), name="matiere_detail"),
    path("matieres/", MatiereList.as_view(), name="matiere_list"),

    path("niveaux-matieres/", GetAllNiveauxAndMatieres.as_view(), name="classe_matiere_list"),

    path("chapitres/<int:pk>/", ChapitreDetail.as_view(), name="chapitre_detail"),
    path("chapitres/", ChapitreList.as_view(), name="chapitre_list"),
    path("exos/", GetExoWithSolutionsFromChapter.as_view(), name="exo_detail"),

    path("categories/<int:pk>/", CategorieDetail.as_view(), name="categorie_detail"),
    path("categories/", CategorieList.as_view(), name="categorie_list"),

    path("utilisateurs/<int:pk>/", UtilisateurDetail.as_view(), name="Utilisateur_detail"),
    path("utilisateurs/", UtilisateurList.as_view(), name="Utilisateur_list"),
    path('utilisateurs/exists/<str:email>/', IsExistingEmail.as_view(), name='is_existing_email'),

    path("branches/<int:pk>/", BrancheDetail.as_view(), name="branche_detail"),
    path("branches/", BrancheList.as_view(), name="branche_list"),

    path("niveaux/", NiveauView.as_view(), name="niveau_list"),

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

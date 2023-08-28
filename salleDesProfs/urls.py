from django.urls import path
from django.conf.urls import include
from salleDesProfs import views
from rest_framework.routers import DefaultRouter
from .views import ProfilProfesseurViewSet, CoursViewSet, EtablissementViewSet
router = DefaultRouter()
router.register("professeurs", ProfilProfesseurViewSet, basename="professeurs")
router.register("cours", CoursViewSet, basename="cours")
router.register("etablissements", EtablissementViewSet, basename="etablissements")

urlpatterns = [
  path('', include(router.urls))
]
  # ''' path("profs/<int:pk>/", ProfilProfesseurDetail.as_view(), name="profil_detail"),
  # path("profs/", ProfilProfesseurList.as_view(), name="profil_list"),
  
  # path("photos/<int:pk>/", PhotoDetail.as_view(), name="photo_detail"),
  # path("photos/", PhotoList.as_view(), name="photo_list"),
  
  # path("categories/<int:pk>/", CategorieDetail.as_view(), name="categorie_detail"),
  # path("categories/", CategorieList.as_view(), name="categorie_list"),
  
  # path("matieres/<int:pk>/", MatiereDetail.as_view(), name="matiere_detail"),
  # path("matieres/", MatiereList.as_view(), name="matiere_list"),
  
  # path("etablissements/<int:pk>/", EtablissementDetail.as_view(), name="etablissement_detail"),
  # path("etablissements/", EtablissementList.as_view(), name="etablissement_list"), '''
  

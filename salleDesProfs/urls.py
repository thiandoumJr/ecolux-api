from django.urls import path
from salleDesProfs import views
from .views import ProfilProfesseurDetail, ProfilProfesseurList, PhotoDetail, PhotoList

urlpatterns = [
  path("profs/<int:pk>/", ProfilProfesseurDetail.as_view(), name="profil_detail"),
  path("profs/", ProfilProfesseurList.as_view(), name="profil_list"),
  
  path("photos/<int:pk>/", PhotoDetail.as_view(), name="photo_detail"),
  path("photos/", PhotoList.as_view(), name="photo_list"),
]
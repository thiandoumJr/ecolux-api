from django.urls import path
from paydunyaAPI import views

urlpatterns = [
    path('paydunya/IPN/', views.paydunyaIPNView),
    path('paydunya/PAYviaPAR/', views.payViaPaydunyaParAPI)
]
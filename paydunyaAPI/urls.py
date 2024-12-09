from django.urls import path
from paydunyaAPI import views

urlpatterns = [
    path('paydunya/IPN/', views.PaydunyaIPNView.as_view()),
    path('paydunya/check/', views.CheckPaymentView.as_view()),
    path('paydunya/check-frais-dossier/', views.CheckPaymentFraisDossierView.as_view()),
    path('paydunya/PAYviaPAR/', views.PayViaPaydunyaParAPIView.as_view()),
    path('paydunya/passSupport/', views.PassView.as_view())
]
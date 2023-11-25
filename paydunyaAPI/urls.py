from django.urls import path
from paydunyaAPI import views

urlpatterns = [
    path('paydunya/IPN/', views.paydunyaIPNView),
    path('paydunya/check/', views.CheckPaymentView.as_view()),
    path('paydunya/PAYviaPAR/', views.PayViaPaydunyaParAPIView.as_view()),
    path('paydunya/passSupport/', views.PassView.as_view())
]
from django.urls import path
from paydunya import views

urlpatterns = [
    path('paydunya/IPN/', views.paydunyaIPNView),
]
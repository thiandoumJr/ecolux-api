"""ecolux URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView
)
from recherches import views


urlpatterns = [
    path('global-data/', views.getGlobalData),
    path('login/', views.login),
    path('logout/', views.LogoutView.as_view()),
    path('profile/', views.ProfileView.as_view()),
    path('register/', views.SignUpView.as_view(), name='auth_register'),
    path('register/<str:email>/', views.SignUpView.as_view(), name='update_user_credentials'),
    path('css/', admin.site.urls),
    path("api/", include("recherches.urls")), 
    path("apis/", include("salleDesProfs.urls")), 
    
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/schema/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc",),
    path("api/schema/swagger-ui/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path('login/', include('rest_framework.urls')),
   
    path('', include('paydunyaAPI.urls')),
    path("__debug__/", include("debug_toolbar.urls")),


    
    # re_path(r'^chapitre/(?P<path>.*)', mptt_urls.view(
    #     model='recherches.models.Chapitre', 
    #     view='recherches.views.Chapitre', 
    #     slug_field='slug', 
    #     trailing_slash=True
    # ), {'extra': 'You may also pass extra options as usual!'}, 
    #         name='chapitre'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

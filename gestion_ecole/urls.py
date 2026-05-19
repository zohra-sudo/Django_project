from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from etudiants import views as etudiant_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', etudiant_views.home, name='home'),
    path('login/', etudiant_views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('etudiants/', include('etudiants.urls')),
    path('formations/', include('formations.urls')),
]
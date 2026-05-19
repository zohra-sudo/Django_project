from django.urls import path
from . import views

urlpatterns = [
    path('formations/', views.liste_formations, name='liste_formations'),
    path('inscrire/<int:pk>/', views.s_inscrire, name='s_inscrire'),
    path('mes-formations/', views.mes_formations, name='mes_formations'),
]
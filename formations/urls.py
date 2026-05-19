from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_formations, name='dashboard_formations'),
    path('ajouter/', views.ajouter_formation, name='ajouter_formation'),
    path('modifier/<int:pk>/', views.modifier_formation, name='modifier_formation'),
    path('supprimer/<int:pk>/', views.supprimer_formation, name='supprimer_formation'),
]
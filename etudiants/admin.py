from django.contrib import admin
from .models import Etudiant

@admin.register(Etudiant)
class EtudiantAdmin(admin.ModelAdmin):
    list_display = ['prenom', 'nom', 'email', 'formation', 'date_inscription']
    search_fields = ['nom', 'prenom', 'email']
    list_filter = ['formation']
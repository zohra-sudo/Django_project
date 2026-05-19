from django.contrib import admin
from .models import Formation

@admin.register(Formation)
class FormationAdmin(admin.ModelAdmin):
    list_display = ['titre', 'duree', 'prix', 'date_creation']
    search_fields = ['titre']
    list_filter = ['date_creation']
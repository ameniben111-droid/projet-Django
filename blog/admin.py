from django.contrib import admin
from .models import Devoir

class DevoirAdmin(admin.ModelAdmin):
    # Cela permet d'afficher plusieurs colonnes dans votre liste
    list_display = ('titre', 'matiere', 'date_limite')
    # Cela ajoute une barre de recherche pour vos révisions
    search_fields = ('titre', 'matiere')

admin.site.register(Devoir, DevoirAdmin)
# Register your models here.

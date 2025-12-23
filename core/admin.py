from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Tricycle

@admin.register(Tricycle)
class TricycleAdmin(admin.ModelAdmin):
    list_display = ('nom', 'cc', 'refroidissement', 'charge', 'benne_hydraulique', 'prix')
    list_filter = ('refroidissement', 'benne_hydraulique')
    search_fields = ('nom', 'description')
    list_editable = ('prix',)  # Permet d'éditer les prix directement
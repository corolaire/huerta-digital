from django.contrib import admin
from .models import Planta

@admin.register(Planta)
class PlantaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "tipo", "frecuencia_riego", "creado")
    search_fields = ("nombre", "tipo")
    list_filter = ("tipo",)
# Register your models here.

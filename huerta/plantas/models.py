from django.db import models
from django.db import models

class Planta(models.Model):
    TIPO_CHOICES = [
        ("interior", "Interior"),
        ("exterior", "Exterior"),
    ]

    nombre = models.CharField(max_length=120)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default="interior")
    cuidados = models.TextField(blank=True)
    frecuencia_riego = models.CharField(max_length=60, blank=True)
    imagen = models.URLField(blank=True, help_text="URL de la imagen (puede usar unsplash/picsum)")
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


# Create your models here.

from django.shortcuts import render
from rest_framework import viewsets
from .models import Planta
from .serializers import PlantaSerializer
from django.shortcuts import render
from django.shortcuts import render

def index(request):
    return render(request, 'plantas/index.html')

class PlantaViewSet(viewsets.ModelViewSet):
    queryset = Planta.objects.all().order_by("-id")
    serializer_class = PlantaSerializer

def index(request):
    return render(request, "plantas/index.html")


# Create your views here.

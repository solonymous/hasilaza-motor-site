from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Tricycle  # Ajoute cette ligne

def home(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def catalogue(request):
    return render(request, 'catalogue.html')
def contact(request):
    return render(request, 'contact.html')
def catalogue(request):
    tricycles = Tricycle.objects.all()
    return render(request, 'catalogue.html', {'tricycles': tricycles})
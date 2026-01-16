from django.shortcuts import render
from django.db.models import Count
from notes.models import Eleve,Enseignant

# Create your views here.



def index (request):
	nombre_eleves = Eleve.objects.count()
	print()
	nombre_enseignants = Enseignant.objects.count()
	context = {
        'nombre_eleves': nombre_eleves,
        'nombre_enseignants': nombre_enseignants
		}
	return render(request, "notes/index.html")

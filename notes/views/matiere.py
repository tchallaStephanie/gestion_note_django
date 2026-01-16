from django.http import HttpResponse 
from notes.models import Matiere
from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import permission_required , login_required

@login_required
@permission_required('notes.matieres')
def matieres (request):
	matieres=Matiere.objects.all()
	context={
		'matieres':matieres
	}
	return render(request, "notes/matieres.html",context)
	
@login_required
@permission_required('notes.matiere')
def matiere (request,matiere_id):
	matiere=get_object_or_404(Matiere,id=matiere_id)
	context={
		'matiere':matiere
	}
	return render(request,"notes/matiere.html",context)

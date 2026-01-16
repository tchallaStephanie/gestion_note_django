from django.http import HttpResponse 
from django.shortcuts import get_object_or_404
from notes.models import Niveau
from django.shortcuts import render
from django.contrib.auth.decorators import permission_required

@permission_required('notes.niveau')
def niveau (request,niveau_id):
	niveau=get_object_or_404(Niveau,id=niveau_id)
	context={
		'niveau':niveau
	}
	return render(request,"notes/niveau.html",context)

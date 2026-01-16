from django.http import HttpResponse 
from django.shortcuts import render
from notes.models import Eleve,Niveau
from django.shortcuts import get_object_or_404
from notes.forms import EleveForm
from django.contrib.auth.decorators import permission_required ,login_required
from django.conf import settings
import os
from django.http import FileResponse
from Templating_ifnti import generate_pdf,generate_niveau_pdf


@login_required
@permission_required('notes.view_eleve')
def eleves (request):
	students=Eleve.objects.all()
	
	#print(student)
	#return HttpResponse(contenus)
	context={
		'students':students
	}
	return render(request, "notes/eleves.html",context)
	

@login_required
@permission_required('notes.view_eleve')
def eleve(request, eleve_id):
    
    student = get_object_or_404(Eleve, id=eleve_id)
    matieres = student.matieres_suivies.all()  
    #print(student)
    context = {
        'student': student,
        'matieres': matieres  
    }
    
    return render(request, "notes/eleve.html", context)


@login_required
@permission_required('notes.add_eleve')

def add_eleve(request):
   
    if request.method == 'POST':
        form = EleveForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Félicitation l'etudiant a bien été créer")  
    else:
        form = EleveForm()  
        
    data={
        'form':form,
    }

    return render(request, 'notes/add_eleve.html', data)

@login_required
@permission_required('notes.change_eleve')

def update_eleve(request,eleve_id):

    student = get_object_or_404(Eleve, id=eleve_id)
    print(student)
    if request.method == 'POST':
        form = EleveForm(request.POST,instance=student)
        if form.is_valid():
            form.save()
            return HttpResponse("Félicitation l'etudiant a bien été modifier")  
    else:
        form = EleveForm(instance=student)  
        
    data={
        'form':form,
        'student': student,
    }

    return render(request, 'notes/update_eleve.html', data)

def listEleves(request):
    eleves=Eleve.objects.all()
    print(eleves)
    context={
        'eleves':eleves
    }
    print(context)
    generate_pdf(context)
    pdf_path=os.path.join(settings.BASE_DIR,'out','liste_eleves.pdf')
    return FileResponse(open(pdf_path,'rb'),content_type='application/pdf')
    

def  liste_niveauElv(request,niveau_id):
    niveau = Niveau.objects.get(id=niveau_id)
    eleves = Eleve.objects.filter(niveau=niveau)
    context = {
        'niveau': niveau,
        'eleves': eleves
    }
    generate_niveau_pdf(context)

    pdf_path = os.path.join(settings.BASE_DIR, 'out','liste_eleves_niveau.pdf')
    return FileResponse(open(pdf_path, 'rb'), content_type='application/pdf')
   




 



    




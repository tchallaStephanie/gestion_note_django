from django.http import HttpResponse 
from notes.forms import EnseignantForm
from django.shortcuts import render
from notes.models import Enseignant
from django.shortcuts import get_object_or_404
from notes.forms import EnseignantForm
from django.contrib.auth.decorators import permission_required ,login_required

@login_required
@permission_required('notes.enseignants')
def enseignants (request):
	teachers=Enseignant.objects.all()
	context={
		'teachers':teachers
	}
	return render(request, "notes/enseignants.html",context)
	

@login_required
@permission_required('notes.enseignant')
def enseignant(request, enseignant_id):
    
    teacher = get_object_or_404(Enseignant, id=enseignant_id)
    context = {
        'teacher': teacher, 
    }
    
    return render(request, "notes/enseignant.html", context)



@login_required
@permission_required('notes.add_enseignant')
def add_enseignant(request):
    if request.method == 'POST':
        form = EnseignantForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Félicitation l'enseignant a bien été créer")  
    else:
        form = EnseignantForm()  
        
    data={
        'form':form,
    }

    return render(request, 'notes/add_enseignant.html', data)

@login_required
@permission_required('notes.update_enseignant')
def update_enseignant(request,enseignant_id):
    teacher = get_object_or_404(Enseignant, id=enseignant_id)
    if request.method == 'POST':
        form = EnseignantForm(request.POST,instance=teacher)
        if form.is_valid():
            form.save()
            return HttpResponse("Félicitation l'enseignant a bien été modifier")  
    else:
        form = EnseignantForm(instance=teacher)  
        
    data={
        'form':form,
        'teacher':teacher
    }

    return render(request, 'notes/update_enseignant.html', data)
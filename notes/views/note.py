from notes.models import Eleve,Matiere,Note,Niveau
from django.shortcuts import get_object_or_404
from django.shortcuts import render
from django.http import HttpResponse 
from notes.forms import NoteForm
from django.contrib.auth.decorators import permission_required , login_required
import os
from django.http import FileResponse
from Templating_ifnti import generate_note_pdf,generate_moyenne_pdf
from django.conf import settings
from django.db.models import Avg


@login_required
@permission_required('notes.add_note')
def add_note(request,eleve_id,matiere_id):
    matiere=get_object_or_404(Matiere,id=matiere_id)
    eleve=get_object_or_404(Eleve,id=eleve_id)
    eleve=get_object_or_404(Eleve,id=eleve_id)
    
    if request.method == 'POST':
        form = NoteForm(request.POST)

        if matiere not in eleve.matieres_suivies.all():
            raise Exception("Cet elève ne suit pas la matière ")
            
        if form.is_valid():
            note=form.save(commit=False) 
            note.eleve=eleve
            note.matiere=matiere 
            note.save()
            return HttpResponse("La note de l'etudiant est bien enrégistrer")  
    else:
        form = NoteForm()  
        
    data={
        'form':form,
        'eleve':eleve,
        'matiere':matiere
    }

    return render(request, 'notes/add_note.html', data)



def notesEleves(request,matiere_id):
    matiere = Matiere.objects.get(id=matiere_id)
    eleves = Eleve.objects.all()
    notes = Note.objects.filter(matiere=matiere).select_related('eleve')
    context = {
        'matiere': matiere,
        'eleves': eleves,
        'notes': notes  
    }

    generate_note_pdf(context)

    pdf_path = os.path.join(settings.BASE_DIR, 'out','liste_eleves_notes.pdf')
    return FileResponse(open(pdf_path, 'rb'), content_type='application/pdf')
   
def notesSynthese(request):
    eleves = Eleve.objects.all()
    matieres = Matiere.objects.all()
    notes = Note.objects.select_related('eleve', 'matiere')
    for elv in eleves:
        elv.moyennes_matieres = {} 

        for mat in matieres:
            moyenne = notes.filter(eleve=elv, matiere=mat).aggregate(Avg('valeur'))['valeur__avg']
            elv.moyennes_matieres[mat.id] = round(moyenne, 2) if moyenne is not None else None

    context = {
        'eleves': eleves,
        'matieres': matieres,
        'notes': notes
    }

    generate_moyenne_pdf(context)

    pdf_path = os.path.join(settings.BASE_DIR, 'out','liste_eleves_moyenne.pdf')
    return FileResponse(open(pdf_path, 'rb'), content_type='application/pdf')






























    #eleve = Eleve.objects.get(id=eleve_id)
    #matiere = Matiere.objects.get(id=matiere_id)
    #matieres_eleve = eleve.matiere_set.all() 
    #print(matiere)

    #data={}

    #if matiere in matieres_eleve: 
        #render(request, "notes/add_note.html",data) 
        #HttpResponse("Bonjour a tout le monde")
        
        
    #if request.method == "POST":
        #valeur=request.POST.get("valeur")
        #note = Note.objects.create(eleve=eleve, matiere=matiere, valeur=valeur)
        #return HttpResponse("Etudiant créer avec succès")

    #else:
        #raise Exception(f"Cet eleve ne suit pas cette matiere")
            

    #return render(request, "notes/add_note.html",data)
    #return HttpResponse("")
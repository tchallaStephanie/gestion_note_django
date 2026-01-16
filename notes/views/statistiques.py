from django.http import HttpResponse 
from django.db.models import Count
from django.db.models import Avg,Sum
from notes.models import Eleve
from notes.models import Enseignant
from notes.models import Matiere
from notes.models import Note
from django.shortcuts import render

def statistique(request):
# 1- Nombre total 
    nbre_eleves=Eleve.objects.count()
    nbre_enseignant=Matiere.objects.count()
    nbre_matiere=Matiere.objects.count()
    nbre_notes=Note.objects.count()

#2- Moyenne generale de toutes les notes par  eleves
    #moyenne_eleve=Note.objects.values_list("valeur","eleve")
   
    moyenne_eleve=[
            {
                "eleve":"",
                "moyenne":"",
            }
        ]
    
    moyenne_general_eleve=[]
    eleves=Eleve.objects.all()
    for e in eleves:
        moyenne_generale=Note.objects.aggregate(moyenne=Avg("valeur"))
        moyenne_eleve["eleve"]=e
        moyenne_general_eleve.append(moyenne_eleve)
        #notes=Note.objects.filter(eleve=e).values_list("valeur",flat=True)
        #notes=Note.objects.aggregate(Sum("valeur"))
        
        #moyenne_eleve=e.note_set.all()
        print(notes)

    #moyenne_matiere=Note.objects.values_list("valeur","matiere")
  
    #moyenne_note_matiere=Note.objects.aggregate(moyenne=Avg("matiere"))


#Liste des eleves et matieres
    matieres=Matiere.objects.all()
    eleves=Eleve.objects.all()

#3- Moyenne des notes par matieres
    #print(moyenne_matiere)


    context={
        'nbre_eleves':nbre_eleves,
        'nbre_enseignant':nbre_enseignant,
        'nbre_matiere':nbre_matiere,
        'nbre_notes':nbre_notes,
        #'moyenne_generale':moyenne_generale,
        #'moyenne_matiere':moyenne_note_matiere,
        'matiere':matieres,
        'eleve':eleves,

	}
    return render(request, "notes/statistiques.html",context)
	
    #return HttpResponse("")
   


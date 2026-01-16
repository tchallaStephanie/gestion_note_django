from django.urls import path

from . import views

app_name="notes"

urlpatterns = [
    path('',views.index,name='index'),
    path('eleves/',views.eleves,name='eleves'),
    path('eleve/<int:eleve_id>/',views.eleve,name='detail_eleve'),
    path('matieres/',views.matieres,name='matieres'),
    path('matiere/<int:matiere_id>/',views.matiere,name='detail_matiere'),
    path('niveau/<int:niveau_id>/',views.niveau,name='detail_niveau'),
    path('statistique/',views.statistique,name='statistique'),
    path('note/<int:eleve_id>/<int:matiere_id>/',views.add_note,name='add_note'),
    path('studentadd/',views.add_eleve,name='add_eleve'),
    path('enseignantadd/',views.add_enseignant,name='add_enseignant'),
    path('studentupdate/<int:eleve_id>/',views.update_eleve,name='update_eleve'),
    path('enseignantupdate/<int:enseignant_id>/',views.update_enseignant,name='update_enseignant'),
    path('enseignants/',views.enseignants,name='enseignants'),
    path('enseignant/<int:enseignant_id>/',views.enseignant,name='detail_enseignant'),
    path('eleve/pdf/', views.listEleves, name='pdf_defaut'),
    path('eleve/pdf/<int:niveau_id>', views.liste_niveauElv, name='pdf_eleve_niveau'),
    path('eleve/notes/pdf/<int:matiere_id>', views.notesEleves, name='pdf_eleve_note'),
    path('eleve/moyenne/pdf/', views.notesSynthese, name='pdf_eleve_moyenne'),
    path('jpl/',views.jpl,name='jpl'),

    
   
]
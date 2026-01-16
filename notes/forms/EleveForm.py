from django import forms
from notes.models import Eleve,Matiere,Niveau
from django.core.exceptions import ValidationError
class EleveForm(forms.ModelForm):
    

    class Meta:
        model = Eleve 
        fields = ['nom','prenom','sexe','date_naissance','niveau','matieres_suivies','user']  
        labels = {
            'nom': 'Nom  ' , 
            'prenom': 'prenom  ' , 
            'sexe': 'sexe  ' , 
            'date_naissance': 'Date de Naissance ' , 
            'niveau': 'niveau  ' ,
            'matieres_suivies' : 'Matiere suivies'
        }

        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'},format='%Y-%m-%d'),
        }


    
    def clean(self):
        cleaned_data = super().clean()
        niveau = cleaned_data.get('niveau')
        if niveau:
            if not niveau.matieres.exists():
                raise ValidationError(
                    f"Il n'existe aucune matière pour le niveau '{niveau}'. Veuillez en ajouter avant de créer un élève."
                )
        return cleaned_data




    def clean_nom(self):
        nom = self.cleaned_data.get('nom')
        if nom:
            nom = nom.strip().upper()
            if not nom.replace(' ', '').isalpha():
                raise ValidationError("Le nom ne doit contenir que des lettres.")
        return nom

    def clean_prenom(self):
        prenom = self.cleaned_data.get('prenom')
        if prenom:
            prenom = prenom.strip().capitalize()
            if not prenom.replace(' ', '').replace('-', '').isalpha():
                raise ValidationError("Le prénom ne doit contenir que des lettres, espaces ou tirets.")
        return prenom




    
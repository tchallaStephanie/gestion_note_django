from django import forms
from notes.models import Enseignant
from django.core.exceptions import ValidationError
class EnseignantForm(forms.ModelForm):
    class Meta:
        model = Enseignant 
        fields = ['nom','prenom','sexe','date_naissance']  
        labels = {
            'nom': 'Nom ' , 
            'prenom': 'prenom  ' , 
            'sexe': 'sexe : ' , 
            'date_naissance': 'date_naissance  ' 
        }

        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'},format='%Y-%m-%d'),
        }



     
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
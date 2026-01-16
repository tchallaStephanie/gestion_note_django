from django.db import models

from .eleve import Eleve

from .matiere import Matiere

from django.core.validators import MaxValueValidator, MinValueValidator

class Note(models.Model):
    valeur=models.FloatField(null=True,blank=True,validators = [
        MinValueValidator(0,"la note doit etre compris entre 0 et 20"),
        MaxValueValidator(20,"la note doit etre compris entre 0 et 20")
        ])
    eleve=models.ForeignKey(Eleve,on_delete=models.CASCADE)
    matiere=models.ForeignKey(Matiere,on_delete=models.CASCADE)
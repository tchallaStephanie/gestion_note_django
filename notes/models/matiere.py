from django.db import models

from .enseignant import Enseignant

from .niveau import Niveau



class Matiere(models.Model):
    
    nom=models.CharField(unique=True)
    enseignant=models.ForeignKey(Enseignant,on_delete=models.CASCADE)
    niveaux=models.ManyToManyField(Niveau,related_name='matieres')

    class Meta:
            verbose_name="Matiere"
            verbose_name_plural="Matieres"

    def __str__(self):
        return f"{self.nom}"


        
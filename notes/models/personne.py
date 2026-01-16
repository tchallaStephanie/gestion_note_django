from django.db import models 
from django.contrib.auth.models import User
class Personne(models.Model):
    sexe_choices=[
        ('M','Masculin'),('F','Feminin')
        ]
    user=models.OneToOneField(User,on_delete=models.CASCADE)    
    nom = models.CharField(max_length=50,null=True)
    prenom = models.CharField(max_length=50,null=True)
    sexe = models.CharField(max_length=1,choices=sexe_choices,null=True)
    date_naissance = models.DateField(null=True)



    class Meta:
        abstract=True    
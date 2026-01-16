from django.db import models

from .personne import Personne

from .niveau import Niveau

from .matiere import Matiere

from django.http import HttpResponse 



class Eleve(Personne):
    matricule=models.CharField(max_length=100, unique=True, blank=True)
    niveau=models.ForeignKey(Niveau,on_delete=models.CASCADE)
    matieres_suivies=models.ManyToManyField(Matiere,blank=True,related_name='eleves',verbose_name="matieres_suivies(Se sont les matieres du niveau)")

    def __str__(self):
        return f"{self.nom} {self.prenom}"
    
    class Meta:
        verbose_name="Eleve"
        verbose_name_plural="Eleves"


    def save(self,*args,**kwargs):
        nom_initiales = self.nom[:2].upper()
        prenom_initiales = self.prenom[:2].upper()
        sexe_char = self.sexe.upper()
        annee_naissance = str(self.date_naissance.year)
        self.matricule = f"{nom_initiales}{prenom_initiales}{sexe_char}{annee_naissance}"
        #Récupération des  matieres suivis dans un niveau
        super().save(*args,**kwargs)
        #matieres_du_niveau = Matiere.objects.filter(niveaux=self.niveau)

        # self.matieres_suivies.set(matieres_du_niveau)
        # #matiere_all=Matiere.objects.all()
        # print(self.matieres_suivies.all())
        # print(matieres_du_niveau



        if not self.matieres_suivies.exists():
            matieres_du_niveau = Matiere.objects.filter(niveaux=self.niveau)
            self.matieres_suivies.set(matieres_du_niveau)





            
        # if matiere_all not in matieres_du_niveau:
        #     return HttpResponse("Cette matiere ne se trouve pas dans le niveau")
        #print(matieres_du_niveau)
        #print(matiere_all)
        



    # def save(self,*args,**kwargs):
    #     eleve=super().save(commit=False)
        
    #     nom_initiales = eleve.nom[:2].upper()
    #     prenom_initiales = eleve.prenom[:2].upper()
    #     sexe_char = eleve.sexe.upper()
    #     annee_naissance = str(eleve.date_naissance.year)
    #     eleve.matricule = f"{nom_initiales}{prenom_initiales}{sexe_char}{annee_naissance}"

    #     if commit:
    #         eleve.save()
    #         matieres_du_niveau = eleve.niveau.matieres.all()
    #         eleve.matieres_suivies.set(matieres_du_niveau)
    #     return eleve         
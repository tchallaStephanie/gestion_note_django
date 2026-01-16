import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ifnti_l3.settings')

import django
django.setup()



from notes.models import Eleve,Niveau
import random
Niveau.objects.all().delete()
Eleve.objects.all().delete()

for i in range(1,4):
    Niveau.objects.create(
        nom=f"L{i}"
    )

for i in range(10):
    Eleve.objects.create(
        matricule=f"matricule{i}",
        nom=f"TCHALLA{i}",
        prenom=f"phanie{i}",
        sexe="F",
        date_naissance="2000-02-02",
        niveau=random.choice(Niveau.objects.all())

    )





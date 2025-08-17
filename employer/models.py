from django.db import models

class Employer(models.Model):
    nom= models.CharField(max_length=100)
    poste= models.CharField(max_length=100)
    email = models.EmailField()
    salaire = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)   
def __str__(self):
        return self.nom
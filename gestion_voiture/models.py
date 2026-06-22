from django.db import models

# Create your models here.
class Voiture(models.Model):
    marque = models.CharField(max_length=100)
    modele = models.CharField(max_length=100)
    annee = models.IntegerField()
    prix_par_jour = models.DecimalField(max_digits=10,decimal_places=2)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.marque} {self.modele}"

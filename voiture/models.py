from django.db import models

class Voiture(models.Models):
    nom = models.charField(max_length=100)
    prix_par_jour = models.DecimalField(max_digits=10,decimal_places=2)
    descrisption = models.textField()
    image = models.ImageField(upload_to='voitures/')

    def__str__(self):
        return self.nom

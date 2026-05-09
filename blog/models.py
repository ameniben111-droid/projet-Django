from django.db import models

class Devoir(models.Model):
    matiere = models.CharField(max_length=100)
    titre = models.CharField(max_length=200)
    description = models.TextField()
    date_limite = models.DateField()

    def __str__(self):
        return self.titre
# Create your models here.



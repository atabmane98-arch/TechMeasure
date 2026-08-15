from django.db import models

class PiecePrismatique(models.Model):
    nom_piece = models.CharField(max_length=100)
    reference = models.CharField(max_length=50, unique=True)

    longueur = models.FloatField()
    largeur = models.FloatField()
    hauteur = models.FloatField()

    volume = models.FloatField()
    surface = models.FloatField()

    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reference} - {self.nom_piece}"
    
class PieceCylindrique(models.Model):
    nom_piece = models.CharField(max_length=100)
    reference = models.CharField(max_length=50, unique=True)

    rayon = models.FloatField()
    hauteur = models.FloatField()

    volume = models.FloatField()
    surface = models.FloatField()

    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reference} - {self.nom_piece}"
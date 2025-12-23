from django.db import models

class Tricycle(models.Model):
    nom = models.CharField(max_length=100, verbose_name="Nom du modèle")
    cc = models.IntegerField(verbose_name="Puissance (cc)")
    refroidissement = models.CharField(max_length=10, choices=[('air', 'Air'), ('eau', 'Eau')], verbose_name="Refroidissement")
    charge = models.CharField(max_length=50, verbose_name="Charge utile")
    benne_hydraulique = models.BooleanField(default=False, verbose_name="Benne hydraulique")
    prix = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Prix (FCFA)")
    description = models.TextField(blank=True, verbose_name="Description")
    image_principale = models.ImageField(upload_to='tricycles/', verbose_name="Image principale")
    image2 = models.ImageField(upload_to='tricycles/', blank=True, verbose_name="Image 2")
    image3 = models.ImageField(upload_to='tricycles/', blank=True, verbose_name="Image 3")

    def __str__(self):
        return f"{self.nom} ({self.cc}cc)"

    class Meta:
        verbose_name = "Tricycle"
        verbose_name_plural = "Tricycles"
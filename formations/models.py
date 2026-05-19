from django.db import models

class Formation(models.Model):
    titre = models.CharField(max_length=200, verbose_name="Titre")
    duree = models.PositiveIntegerField(verbose_name="Durée (heures)")
    prix = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Prix (MAD)")
    description = models.TextField(blank=True, verbose_name="Description")
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre

    class Meta:
        verbose_name = "Formation"
        verbose_name_plural = "Formations"
        ordering = ['-date_creation']
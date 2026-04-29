from django.db import models

class Livre(models.Model):
    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=100)
    description = models.TextField()
    date_publication = models.DateField()
    image = models.ImageField(upload_to='couvertures/', null=True, blank=True)

    def __str__(self):
        return self.titre


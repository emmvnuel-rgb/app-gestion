from django.db import models
from datetime import timedelta

class Agent(models.Model):
    class Genre(models.TextChoices):
        FEMME = 'F', 'Femme'
        HOMME = 'M', 'Homme'

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    genre = models.CharField(choices=Genre.choices, max_length=5)

    def __str__(self):
        return f"{self.prenom} {self.nom}"
    

class Pret(models.Model):
    agent = models.CharField(max_length=100)
    date_prise = models.DateField(auto_now_add=True) 
    montant = models.IntegerField()
    echeance = models.IntegerField(help_text="Délai en jours")
    type_de_pret = models.CharField
    
    
    @property
    def date_remboursement(self):
        return self.date_prise + timedelta(days=60)

    def __str__(self):
        return f"Prêt de {self.montant} pour {self.agent}"    
    

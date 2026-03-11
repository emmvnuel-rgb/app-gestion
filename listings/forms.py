from django import forms
from .models import Pret 
class PretForm (forms.ModelForm):
    class Meta:
        model = Pret
        fields = ['agent','montant','echeance',]
        
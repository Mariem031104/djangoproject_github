from django import forms
from .models import Expedition


class ExpeditionForm(forms.ModelForm):
    class Meta:
        model = Expedition
        # entreprise, reference et statut : jamais fournis par le client
        fields = ['ville_depart', 'ville_arrivee', 'poids_kg',
                  'date_souhaitee', 'description']
        widgets = {
            # format ISO obligatoire, sinon la date n'est pas pré-remplie
            # à la modification (LANGUAGE_CODE = 'fr-fr' l'affiche en jj/mm/aaaa)
            'date_souhaitee': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d',
            ),
            'description': forms.Textarea(attrs={'rows': 3}),
        }
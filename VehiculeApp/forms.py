from django import forms
from .models import Vehicule, Mission


class VehiculeForm(forms.ModelForm):
    class Meta:
        model = Vehicule
        exclude = ['entreprise']


class MissionForm(forms.ModelForm):
    class Meta:
        model = Mission
        fields = ['vehicule', 'depart', 'arrivee', 'date_depart']

    def __init__(self, *args, entreprise=None, **kwargs):
        super().__init__(*args, **kwargs)
        if entreprise is not None:
            self.fields['vehicule'].queryset = Vehicule.objects.filter(entreprise=entreprise)
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, DeleteView

from EntrepriseApp.models import Entreprise
from ExpeditionApp.models import Expedition
from VehiculeApp.models import Vehicule
from .models import Offre


class OffreListView(ListView):
    model = Offre
    template_name = 'offres/liste.html'
    context_object_name = 'offres'

    def get_queryset(self):
        return (
            Offre.objects
            .select_related('expedition', 'transporteur', 'vehicule')
            .order_by('-pk')
        )


class OffreDetailView(DetailView):
    model = Offre
    template_name = 'offres/detail.html'
    context_object_name = 'offre'

    def get_queryset(self):
        return Offre.objects.select_related('expedition', 'transporteur', 'vehicule')


class OffreDeleteView(DeleteView):
    model = Offre
    template_name = 'offres/confirm_delete.html'
    context_object_name = 'offre'
    success_url = reverse_lazy('offres:liste')


class OffreCreateView(CreateView):
    model = Offre
    fields = ['expedition', 'vehicule', 'prix', 'delai_jours']  # ni statut, ni transporteur
    template_name = 'offres/form.html'

    def get_entreprise_courante(self):
        return get_object_or_404(
            Entreprise,
            pk=self.kwargs['entreprise_id'],
            type_entreprise='transporteur',
        )

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['expedition'].queryset = Expedition.objects.filter(statut='publiee')
        form.fields['vehicule'].queryset = Vehicule.objects.filter(
            entreprise=self.get_entreprise_courante()
        )
        return form

    def form_valid(self, form):
        form.instance.transporteur = self.get_entreprise_courante()
        try:
            return super().form_valid(form)
        except ValidationError as e:
            form.add_error(None, e.messages)
            return self.form_invalid(form)

    def get_success_url(self):
        return reverse(
            'expeditions:detail',
            kwargs={'reference': self.object.expedition.reference},
        )
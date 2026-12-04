from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from EntrepriseApp.mixins import TransporteurRequisMixin
from .models import Vehicule, Mission
from .forms import VehiculeForm, MissionForm


# ---------- Mixins ----------

# Seuls les véhicules de l'entreprise connectée sont visibles
class VehiculesDeMonEntrepriseMixin:
    def get_queryset(self):
        return Vehicule.objects.filter(entreprise=self.request.user.entreprise)


# Seules les missions de l'entreprise connectée sont visibles
class MissionsDeMonEntrepriseMixin:
    def get_queryset(self):
        return Mission.objects.filter(entreprise=self.request.user.entreprise)


# Envoie l'entreprise au formulaire (pour filtrer la liste des véhicules)
class MissionFormKwargsMixin:
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['entreprise'] = self.request.user.entreprise
        return kwargs


# ---------- Véhicules ----------

class Vehicule_list(TransporteurRequisMixin, VehiculesDeMonEntrepriseMixin, ListView):
    model = Vehicule
    template_name = 'vehicule/list_vehicule.html'
    context_object_name = 'liste'


class Vehicule_details(TransporteurRequisMixin, VehiculesDeMonEntrepriseMixin, DetailView):
    model = Vehicule
    template_name = 'vehicule/detail.html'
    context_object_name = 'vehicule'


class Vehicule_create(TransporteurRequisMixin, CreateView):
    model = Vehicule
    form_class = VehiculeForm
    template_name = 'vehicule/form_vehicule.html'
    success_url = reverse_lazy('List_Vehicule')

    def form_valid(self, form):
        form.instance.entreprise = self.request.user.entreprise   # fixée côté serveur
        return super().form_valid(form)


class Vehicule_update(TransporteurRequisMixin, VehiculesDeMonEntrepriseMixin, UpdateView):
    model = Vehicule
    form_class = VehiculeForm
    template_name = 'vehicule/form_vehicule.html'
    success_url = reverse_lazy('List_Vehicule')


class Vehicule_delete(TransporteurRequisMixin, VehiculesDeMonEntrepriseMixin, DeleteView):
    model = Vehicule
    template_name = 'vehicule/confirm_delete.html'
    success_url = reverse_lazy('List_Vehicule')


# ---------- Missions ----------

class Mission_list(TransporteurRequisMixin, MissionsDeMonEntrepriseMixin, ListView):
    model = Mission
    template_name = 'mission/list_mission.html'
    context_object_name = 'liste'


class Mission_details(TransporteurRequisMixin, MissionsDeMonEntrepriseMixin, DetailView):
    model = Mission
    template_name = 'mission/detail.html'
    context_object_name = 'mission'


class Mission_create(TransporteurRequisMixin, MissionFormKwargsMixin, CreateView):
    model = Mission
    form_class = MissionForm
    template_name = 'mission/form_mission.html'
    success_url = reverse_lazy('List_Mission')

    def form_valid(self, form):
        form.instance.entreprise = self.request.user.entreprise   # fixée côté serveur
        return super().form_valid(form)


class Mission_update(TransporteurRequisMixin, MissionsDeMonEntrepriseMixin, MissionFormKwargsMixin, UpdateView):
    model = Mission
    form_class = MissionForm
    template_name = 'mission/form_mission.html'
    success_url = reverse_lazy('List_Mission')


class Mission_delete(TransporteurRequisMixin, MissionsDeMonEntrepriseMixin, DeleteView):
    model = Mission
    template_name = 'mission/confirm_delete.html'
    success_url = reverse_lazy('List_Mission')
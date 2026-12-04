from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView

from EntrepriseApp.mixins import ChargeurRequisMixin
from .forms import ExpeditionForm
from .models import Expedition


# ---------- Pages publiques ----------

class ExpeditionListView(ListView):
    model = Expedition
    template_name = 'expedition/list_Expedition.html'
    context_object_name = 'expeditions'


class ExpeditionDetailView(DetailView):
    model = Expedition
    template_name = 'expedition/detail.html'
    slug_field = 'reference'
    slug_url_kwarg = 'reference'


# ---------- Mixin d'appartenance ----------

class ExpeditionsDeMonEntrepriseMixin:
    def get_queryset(self):
        return Expedition.objects.filter(entreprise=self.request.user.entreprise)


# ---------- Pages protégées (chargeur uniquement) ----------

class ExpeditionCreateView(ChargeurRequisMixin, CreateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = 'expedition/form_expedition.html'
    success_url = reverse_lazy('expeditions:liste')

    def form_valid(self, form):
        form.instance.entreprise = self.request.user.entreprise
        return super().form_valid(form)


class ExpeditionUpdateView(ChargeurRequisMixin,
                           ExpeditionsDeMonEntrepriseMixin,
                           UpdateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = 'expedition/form_expedition.html'
    slug_field = 'reference'
    slug_url_kwarg = 'reference'
    success_url = reverse_lazy('expeditions:liste')


class ExpeditionDeleteView(ChargeurRequisMixin,
                           ExpeditionsDeMonEntrepriseMixin,
                           DeleteView):
    model = Expedition
    template_name = 'expedition/confirm_delete.html'
    slug_field = 'reference'
    slug_url_kwarg = 'reference'
    success_url = reverse_lazy('expeditions:liste')
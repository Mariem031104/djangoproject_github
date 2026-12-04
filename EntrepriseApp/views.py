from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView

from .forms import InscriptionForm, EntrepriseForm
from .models import Entreprise


# ---------- Inscription ----------

class InscriptionView(CreateView):
    form_class = InscriptionForm
    template_name = 'registration/inscription.html'
    success_url = reverse_lazy('Create_Entreprise')   # après inscription : créer son entreprise

    def form_valid(self, form):
        response = super().form_valid(form)   # crée l'utilisateur (self.object)
        login(self.request, self.object)      # ouvre sa session
        return response


# ---------- Pages publiques ----------

class Entreprise_list(ListView):
    model = Entreprise
    template_name = 'entreprises/liste.html'
    context_object_name = 'entreprises'


class Entreprise_details(DetailView):
    model = Entreprise
    template_name = 'entreprises/detail.html'


# ---------- Mixin d'appartenance ----------

class MonEntrepriseMixin:
    def get_queryset(self):
        return Entreprise.objects.filter(gerant=self.request.user)      # CORRIGÉ


# ---------- Pages protégées ----------

class Entreprise_create(LoginRequiredMixin, CreateView):
    model = Entreprise
    form_class = EntrepriseForm
    template_name = 'form.html'
    success_url = reverse_lazy('expeditions:liste')                     # CORRIGÉ

    def dispatch(self, request, *args, **kwargs):
        # relation 1-1 : un utilisateur qui a déjà une entreprise ne peut pas en créer une 2e
        if request.user.is_authenticated and hasattr(request.user, 'entreprise'):
            return redirect('Details_Entreprise', pk=request.user.entreprise.pk)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.gerant = self.request.user                        # CORRIGÉ
        return super().form_valid(form)


class Entreprise_update(LoginRequiredMixin, MonEntrepriseMixin, UpdateView):
    model = Entreprise
    form_class = EntrepriseForm
    template_name = 'form.html'
    success_url = reverse_lazy('List_Entreprise')


class Entreprise_delete(LoginRequiredMixin, MonEntrepriseMixin, DeleteView):
    model = Entreprise
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('List_Entreprise')
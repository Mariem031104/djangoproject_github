from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Entreprise
from .forms import EntrepriseForm, InscriptionForm


# ---------- Inscription ----------
class InscriptionView(CreateView):
    form_class = InscriptionForm
    template_name = 'registration/inscription.html'
    success_url = reverse_lazy('Create_Entreprise')   # nom de ta route de création (voir urls.py)

    def form_valid(self, form):
        response = super().form_valid(form)   # crée l'utilisateur (self.object)
        login(self.request, self.object)      # ouvre sa session
        return response


# ---------- Lecture : public ----------
class Entreprise_list(ListView):
    model = Entreprise
    template_name = 'entreprise/list_entreprise.html'
    context_object_name = 'liste'


class Entreprise_details(DetailView):
    model = Entreprise
    template_name = 'entreprise/detail.html'
    context_object_name = 'entreprise'


# ---------- Écriture : réservé aux utilisateurs connectés ----------
class Entreprise_create(LoginRequiredMixin, CreateView):
    model = Entreprise
    form_class = EntrepriseForm
    template_name = 'entreprise/form_entreprise.html'
    success_url = reverse_lazy('List_Entreprise')

    def dispatch(self, request, *args, **kwargs):
        # relation 1-1 : un utilisateur ne peut avoir qu'une seule entreprise
        if request.user.is_authenticated and hasattr(request.user, 'entreprise'):
            return redirect('List_Entreprise')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.utilisateur = self.request.user   # jamais choisi par le client
        return super().form_valid(form)


class Entreprise_update(LoginRequiredMixin, UpdateView):
    model = Entreprise
    form_class = EntrepriseForm
    template_name = 'entreprise/form_entreprise.html'
    success_url = reverse_lazy('List_Entreprise')

    def get_queryset(self):
        # on ne peut modifier que sa propre entreprise
        return Entreprise.objects.filter(utilisateur=self.request.user)


class Entreprise_delete(LoginRequiredMixin, DeleteView):
    model = Entreprise
    template_name = 'entreprise/confirm_delete.html'
    success_url = reverse_lazy('List_Entreprise')

    def get_queryset(self):
        # on ne peut supprimer que sa propre entreprise
        return Entreprise.objects.filter(utilisateur=self.request.user)
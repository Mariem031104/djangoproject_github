from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView

from .models import Expedition
from .form import ExpeditionForm
from OffreApp.models import Offre


# ---------- Vues simples (atelier précédent) ----------

def home(request):
    return HttpResponse("<h1>Welcome to Expedition App ...</h1>")


def welcome(request, name):
    return HttpResponse(f"<h1>hello {name}</h1>")


# ---------- FBV en lecture (gardées comme référence) ----------

def listExpedition(request):
    liste = Expedition.objects.all()
    return render(request, 'expedition/list_expedition.html', {"liste": liste})


def detailsExpedition(request, pk):
    expedition = get_object_or_404(Expedition, pk=pk)
    return render(request, 'expedition/detail.html', {'expedition': expedition})


# ---------- CBV ----------

class Expedition_list(ListView):
    model = Expedition
    template_name = 'expedition/list_expedition.html'
    context_object_name = 'liste'

    def get_queryset(self):
        return Expedition.objects.select_related('entreprise').order_by('-pk')


class Expedition_details(DetailView):
    model = Expedition
    template_name = 'expedition/detail.html'
    context_object_name = 'expedition'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['offres'] = Offre.objects.filter(
            expedition=self.object
        ).select_related('transporteur', 'vehicule')
        return context


class Expedition_create(CreateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = 'expedition/form_expedition.html'
    success_url = reverse_lazy('List_Expedition')


class Expedition_update(UpdateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = 'expedition/form_expedition.html'
    success_url = reverse_lazy('List_Expedition')


class Expedition_delete(DeleteView):
    model = Expedition
    template_name = 'expedition/confirm_delete.html'
    success_url = reverse_lazy('List_Expedition')
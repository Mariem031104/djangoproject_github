from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView

from .models import Expedition
from .form import ExpeditionForm


def home(request):
    return HttpResponse("<h1>Welcome to Expedition App ...</h1>")


def welcome(request, name):
    return HttpResponse(f"<h1>hello {name}</h1>")


def listExpedition(request):
    liste = Expedition.objects.all()
    return render(request, 'expedition/list_expedition.html', {"liste": liste})


def detailsExpedition(request, pk):
    expedition = get_object_or_404(Expedition, pk=pk)
    return render(request, 'expedition/detail.html', {'expedition': expedition})


def deleteExpedition(request, pk):
    expedition = get_object_or_404(Expedition, pk=pk)
    expedition.delete()
    return redirect('list')


class Expedition_list(ListView):
    model = Expedition
    template_name = 'expedition/list_expedition.html'
    context_object_name = 'liste'


class Expedition_details(DetailView):
    model = Expedition
    template_name = 'expedition/detail.html'
    context_object_name = 'expedition'


class Expedition_create(CreateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = 'expedition/form_expedition.html'
    success_url = reverse_lazy('list')


class Expedition_update(UpdateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = 'expedition/form_expedition.html'
    success_url = reverse_lazy('list')


class Expedition_delete(DeleteView):
    model = Expedition
    template_name = 'expedition/confirm_delete.html'
    success_url = reverse_lazy('list')
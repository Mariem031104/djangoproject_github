from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Vehicule
from .forms import VehiculeForm


class Vehicule_list(ListView):
    model = Vehicule
    template_name = 'vehicule/list_vehicule.html'
    context_object_name = 'liste'


class Vehicule_details(DetailView):
    model = Vehicule
    template_name = 'vehicule/detail.html'
    context_object_name = 'vehicule'


class Vehicule_create(CreateView):
    model = Vehicule
    form_class = VehiculeForm
    template_name = 'vehicule/form_vehicule.html'
    success_url = reverse_lazy('List_Vehicule')


class Vehicule_update(UpdateView):
    model = Vehicule
    form_class = VehiculeForm
    template_name = 'vehicule/form_vehicule.html'
    success_url = reverse_lazy('List_Vehicule')


class Vehicule_delete(DeleteView):
    model = Vehicule
    template_name = 'vehicule/confirm_delete.html'
    success_url = reverse_lazy('List_Vehicule')
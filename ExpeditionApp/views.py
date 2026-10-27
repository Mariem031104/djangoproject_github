from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Expedition


def home(request):
    return HttpResponse("<h1>Welcome to Expedition App ...</h1>")


def welcome(request, name):
    return HttpResponse(f"<h1>hello {name}</h1>")


def listExpedition(request):
    liste = Expedition.objects.all()
    return render(request, 'expedition/list_Expedition.html', {"liste": liste})


def detailsExpedition(request, pk):
    expedition = get_object_or_404(Expedition, pk=pk)
    return render(request, 'expedition/detail.html', {'expedition': expedition})


def deleteExpedition(request, pk):
    expedition = get_object_or_404(Expedition, pk=pk)
    expedition.delete()
    return redirect('list')
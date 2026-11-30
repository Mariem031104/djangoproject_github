from django.urls import path
from . import views

urlpatterns = [
    path('', views.Entreprise_list.as_view(), name='List_Entreprise'),
    path('<int:pk>/', views.Entreprise_details.as_view(), name='Details_Entreprise'),
    path('ajouter/', views.Entreprise_create.as_view(), name='Create_Entreprise'),
    path('<int:pk>/modifier/', views.Entreprise_update.as_view(), name='Update_Entreprise'),
    path('<int:pk>/supprimer/', views.Entreprise_delete.as_view(), name='Delete_Entreprise'),
]
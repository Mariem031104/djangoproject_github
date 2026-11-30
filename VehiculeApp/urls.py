from django.urls import path
from . import views

urlpatterns = [
    path('vehicule_list/', views.Vehicule_list.as_view(), name='List_Vehicule'),
    path('vehicule_details/<int:pk>/', views.Vehicule_details.as_view(), name='Details_Vehicule'),
    path('vehicule_create/', views.Vehicule_create.as_view(), name='Create_Vehicule'),
    path('vehicule_update/<int:pk>/', views.Vehicule_update.as_view(), name='Update_Vehicule'),
    path('vehicule_delete/<int:pk>/', views.Vehicule_delete.as_view(), name='Delete_Vehicule'),
]
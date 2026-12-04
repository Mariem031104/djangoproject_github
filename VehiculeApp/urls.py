from django.urls import path
from . import views

urlpatterns = [
    # --- Véhicules (inchangé) ---
    path('vehicule_list/', views.Vehicule_list.as_view(), name='List_Vehicule'),
    path('vehicule_details/<int:pk>/', views.Vehicule_details.as_view(), name='Details_Vehicule'),
    path('vehicule_create/', views.Vehicule_create.as_view(), name='Create_Vehicule'),
    path('vehicule_update/<int:pk>/', views.Vehicule_update.as_view(), name='Update_Vehicule'),
    path('vehicule_delete/<int:pk>/', views.Vehicule_delete.as_view(), name='Delete_Vehicule'),

    # --- Missions (nouveau) ---
    path('mission_list/', views.Mission_list.as_view(), name='List_Mission'),
    path('mission_details/<int:pk>/', views.Mission_details.as_view(), name='Details_Mission'),
    path('mission_create/', views.Mission_create.as_view(), name='Create_Mission'),
    path('mission_update/<int:pk>/', views.Mission_update.as_view(), name='Update_Mission'),
    path('mission_delete/<int:pk>/', views.Mission_delete.as_view(), name='Delete_Mission'),
]
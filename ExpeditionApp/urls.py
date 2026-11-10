from django.urls import path
from .views import (
    home,
    welcome,
    listExpedition,
    detailsExpedition,
    deleteExpedition,
    Expedition_list,
    Expedition_details,
    Expedition_create,
    Expedition_update,
    Expedition_delete,
)

urlpatterns = [
    path('home/', home, name='home'),
    path('welcome/<str:name>/', welcome, name='welcome'),
    path('list/', listExpedition, name='list'),
    path('details/<int:pk>/', detailsExpedition, name='details'),
    path('delete/<int:pk>/', deleteExpedition, name='delete'),
    path('expedition_list/', Expedition_list.as_view(), name='List_Expedition'),
    path('expedition_details/<int:pk>/', Expedition_details.as_view(), name='Details_Expedition'),
    path('expedition_create/', Expedition_create.as_view(), name='Create_Expedition'),
    path('expedition_update/<int:pk>/', Expedition_update.as_view(), name='Update_Expedition'),
    path('expedition_delete/<int:pk>/', Expedition_delete.as_view(), name='Delete_Expedition'),
]
from django.contrib import admin
from django.urls import path, include

from EntrepriseApp.views import InscriptionView

urlpatterns = [
    path('admin/', admin.site.urls),

    # Authentification (l'inscription avant include(auth.urls))
    path('comptes/inscription/', InscriptionView.as_view(), name='inscription'),
    path('comptes/', include('django.contrib.auth.urls')),

    path('entreprises/', include('EntrepriseApp.urls')),
    path('expeditions/', include('ExpeditionApp.urls')),
    path('offres/', include('OffreApp.urls')),
    path('vehicules/', include('VehiculeApp.urls')),
]
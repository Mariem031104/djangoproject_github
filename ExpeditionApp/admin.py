# ExpeditionApp/admin.py
from django.contrib import admin, messages
from django.core.exceptions import ValidationError
from django.db.models import Q
from django.utils import timezone
from django.utils.html import format_html

from OffreApp.models import Offre
from .models import Expedition


class EnRetardFilter(admin.SimpleListFilter):
    title = 'En retard'
    parameter_name = 'en_retard'

    def lookups(self, request, model_admin):
        return (
            ('oui', 'En retard'),
            ('non', 'Pas en retard'),
        )

    def queryset(self, request, queryset):
        aujourdhui = timezone.localdate()
        en_retard = Q(date_souhaitee__lt=aujourdhui) & ~Q(statut='livree')

        if self.value() == 'oui':
            return queryset.filter(en_retard)
        if self.value() == 'non':
            return queryset.exclude(en_retard)
        return queryset


class OffreInline(admin.StackedInline):
    model = Offre
    fk_name = 'expedition'
    extra = 0
    can_delete = False
    show_change_link = True
    fields = ('transporteur', 'vehicule', 'prix', 'delai_jours', 'statut')
    readonly_fields = ('transporteur', 'vehicule', 'prix', 'delai_jours', 'statut')

    def has_add_permission(self, request, obj=None):
        return False


@admin.action(description="Clôturer les expéditions sélectionnées")
def cloturer_expeditions(modeladmin, request, queryset):
    cloturees = 0
    erreurs = 0

    for expedition in queryset.filter(statut='en_cours'):
        expedition.statut = 'livree'
        try:
            expedition.full_clean()
            expedition.save()
            cloturees += 1
        except ValidationError:
            erreurs += 1

    ignorees = queryset.count() - cloturees - erreurs
    modeladmin.message_user(
        request,
        f"{cloturees} expédition(s) clôturée(s), "
        f"{ignorees} ignorée(s) (pas en cours), {erreurs} en erreur.",
        level=messages.SUCCESS if erreurs == 0 else messages.WARNING,
    )


@admin.register(Expedition)
class ExpeditionAdmin(admin.ModelAdmin):
    list_display = ('reference', 'ville_depart', 'ville_arrivee', 'poids_kg',
                    'statut', 'statut_colore', 'date_souhaitee', 'entreprise')
    list_filter = ('statut', EnRetardFilter)
    search_fields = ('reference', 'ville_depart', 'ville_arrivee',
                     'entreprise__raison_sociale')
    list_editable = ('statut', 'date_souhaitee')
    readonly_fields = ('reference', 'created_at', 'updated_at')
    ordering = ('-date_souhaitee',)
    date_hierarchy = 'date_souhaitee'
    list_per_page = 5
    inlines = [OffreInline]
    actions = [cloturer_expeditions]

    fieldsets = (
        ('Informations', {
            'fields': ('reference', 'entreprise', 'ville_depart', 'ville_arrivee',
                       'date_souhaitee', 'poids_kg', 'statut'),
        }),
        ('Informations système', {
            'fields': ('created_at', 'updated_at'),
        }),
    )

    @admin.display(description='Badge statut')
    def statut_colore(self, obj):
        couleurs = {
            'publiee': '#F0AD4E',
            'attribuee': '#5BC0DE',
            'en_cours': '#337AB7',
            'livree': '#5CB85C',
            'annulee': '#D9534F',
        }
        return format_html(
            '<span style="color:white;background:{};padding:3px 8px;border-radius:4px;">{}</span>',
            couleurs.get(obj.statut, '#999'),
            obj.get_statut_display(),
        )
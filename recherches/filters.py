from django_filters import rest_framework as filters
from .models import (Livre, Niveau, Classe, Branche)

class LivreFilter(filters.FilterSet):
    niveauxFilter = filters.ModelMultipleChoiceFilter(
        field_name = 'niveaux__id',
        to_field_name = 'id',
        queryset = Niveau.objects.all()
    )
    classesFilter = filters.ModelMultipleChoiceFilter(
        field_name = 'classes__id',
        to_field_name = 'id',
        queryset = Classe.objects.all()
    )
    branchesFilter = filters.ModelMultipleChoiceFilter(
        field_name = 'branches__id',
        to_field_name = 'id',
        queryset = Branche.objects.all()
    )

    class Meta:
        model = Livre
        fields = ('niveauxFilter','classesFilter', 'branchesFilter')
        
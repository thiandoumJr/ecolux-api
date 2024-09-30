from django_filters import rest_framework as filters
from .models import (Livre, Niveau)

class LivreFilter(filters.FilterSet):
    niveauxFilter = filters.ModelMultipleChoiceFilter(
        field_name = 'niveaux__id',
        to_field_name = 'id',
        queryset = Niveau.objects.all()
    )

    class Meta:
        model = Livre
        fields = ('niveauxFilter',)
        
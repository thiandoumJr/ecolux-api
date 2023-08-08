from django_filters import rest_framework as filters
from .models import Livre

class LivreFilter(filters.FilterSet):
    class Meta:
        model = Livre
        fields = {
            'niveaux': ['in'],
            'classes': ['in'],
            'branches': ['in']
            }
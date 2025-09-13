from django import forms
from .models import EquipoFut

class EquipoForm(forms.ModelForm):
    class Meta:
        model = EquipoFut
        fields = ["team_name", "city", "stadium"]
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import cupos_disponibles


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class ReservaForm(forms.Form):
    participantes = forms.IntegerField(
        min_value=1,
        label='Cantidad de participantes',
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
    )

    #La vista le pasa la experiencia para que el formulario sepa contra qué comparar.
    def __init__(self, *args, experiencia=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.experiencia = experiencia

    #Compara con los cupos y lanza un error si se pasa.
    def clean_participantes(self):
        participantes = self.cleaned_data['participantes']
        disponibles = cupos_disponibles(self.experiencia)
        if participantes > disponibles:
            raise forms.ValidationError(f'Solo quedan {disponibles} cupos disponibles.')
        return participantes
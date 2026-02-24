from django import forms
from .models import Articulo

class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = '__all__'
        widgets = {
            'fecha_ultima_compra': forms.DateInput(attrs={'type': 'date'}),
        }
from django import forms
from django.forms import ModelForm, ValidationError, inlineformset_factory
from .models import Integrante, Projeto


class ProjetoForm(ModelForm):
    class Meta:
        model = Projeto
        fields = ['titulo', 'resumo', 'area', 'orientador', 'coorientador','banner']

    def clean_titulo(self):
        titulo = self.cleaned_data['titulo']
        if titulo.is_upper():
            self.add_error('titulo', 'o titulo nao pode ser escrito todo em letras maiusculas')

integranteFormSet = inlineformset_factory(
    Projeto,
    Integrante,
    fields = ['nome', 'matricula'],
    min_num=1,
    validate_min=True,
    extra=2
)
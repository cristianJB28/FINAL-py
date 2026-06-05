from django import forms
from .models import Carrera, Profesor, Materia, Semestre, Estudiante, Nota


class CarreraForm(forms.ModelForm):
    class Meta:
        model = Carrera
        fields = '__all__'


class ProfesorForm(forms.ModelForm):
    class Meta:
        model = Profesor
        fields = '__all__'


class MateriaForm(forms.ModelForm):
    class Meta:
        model = Materia
        fields = '__all__'


class SemestreForm(forms.ModelForm):
    class Meta:
        model = Semestre
        fields = '__all__'


class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = '__all__'


class NotaForm(forms.ModelForm):
    class Meta:
        model = Nota
        fields = '__all__'

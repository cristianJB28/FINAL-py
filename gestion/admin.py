from django.contrib import admin
from .models import Carrera, Profesor, Materia, Semestre, Estudiante, Nota


# ==================== Registro de Modelos en Admin ====================

@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'duracion_semestres')
    search_fields = ('nombre',)


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'cedula', 'especialidad')
    search_fields = ('nombre', 'cedula')


@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'codigo', 'nombre', 'creditos', 'profesor', 'carrera')
    search_fields = ('nombre', 'codigo')
    list_filter = ('carrera', 'profesor')


@admin.register(Semestre)
class SemestreAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio', 'activo')
    list_filter = ('activo',)


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'cedula', 'carrera', 'semestre_actual')
    search_fields = ('nombre', 'cedula')
    list_filter = ('carrera',)


@admin.register(Nota)
class NotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'estudiante', 'materia', 'semestre', 'nota1', 'nota2', 'nota3', 'promedio', 'estado')
    search_fields = ('estudiante__nombre', 'materia__nombre')
    list_filter = ('semestre', 'materia__carrera')

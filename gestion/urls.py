from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    # Carreras
    path('carreras/', views.lista_carreras, name='lista_carreras'),
    path('carreras/crear/', views.crear_carrera, name='crear_carrera'),
    path('carreras/editar/<int:pk>/', views.editar_carrera, name='editar_carrera'),
    path('carreras/eliminar/<int:pk>/', views.eliminar_carrera, name='eliminar_carrera'),

    # Profesores
    path('profesores/', views.lista_profesores, name='lista_profesores'),
    path('profesores/crear/', views.crear_profesor, name='crear_profesor'),
    path('profesores/editar/<int:pk>/', views.editar_profesor, name='editar_profesor'),
    path('profesores/eliminar/<int:pk>/', views.eliminar_profesor, name='eliminar_profesor'),

    # Materias
    path('materias/', views.lista_materias, name='lista_materias'),
    path('materias/crear/', views.crear_materia, name='crear_materia'),
    path('materias/editar/<int:pk>/', views.editar_materia, name='editar_materia'),
    path('materias/eliminar/<int:pk>/', views.eliminar_materia, name='eliminar_materia'),

    # Semestres
    path('semestres/', views.lista_semestres, name='lista_semestres'),
    path('semestres/crear/', views.crear_semestre, name='crear_semestre'),
    path('semestres/editar/<int:pk>/', views.editar_semestre, name='editar_semestre'),
    path('semestres/eliminar/<int:pk>/', views.eliminar_semestre, name='eliminar_semestre'),

    # Estudiantes
    path('estudiantes/', views.lista_estudiantes, name='lista_estudiantes'),
    path('estudiantes/crear/', views.crear_estudiante, name='crear_estudiante'),
    path('estudiantes/editar/<int:pk>/', views.editar_estudiante, name='editar_estudiante'),
    path('estudiantes/eliminar/<int:pk>/', views.eliminar_estudiante, name='eliminar_estudiante'),
    path('estudiantes/detalle/<int:pk>/', views.detalle_estudiante, name='detalle_estudiante'),

    # Notas
    path('notas/', views.lista_notas, name='lista_notas'),
    path('notas/crear/', views.crear_nota, name='crear_nota'),
    path('notas/editar/<int:pk>/', views.editar_nota, name='editar_nota'),
    path('notas/eliminar/<int:pk>/', views.eliminar_nota, name='eliminar_nota'),
]

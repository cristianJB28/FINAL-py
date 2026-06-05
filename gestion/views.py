from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Carrera, Profesor, Materia, Semestre, Estudiante, Nota
from .forms import CarreraForm, ProfesorForm, MateriaForm, SemestreForm, EstudianteForm, NotaForm


# ==================== INICIO ====================
def inicio(request):
    # Uso de la estructura while (Requisito Obligatorio)
    semestres_list = list(Semestre.objects.all().order_by('nombre'))
    total_recaudado_estimado = 0
    i = 0
    
    # Calculamos un estimado de recaudo iterando con while
    while i < len(semestres_list):
        semestre = semestres_list[i]
        # Estimamos recaudo multiplicando precio del semestre por total de estudiantes
        estudiantes_en_semestre = Estudiante.objects.filter(semestre_actual=semestre).count()
        total_recaudado_estimado += (semestre.precio * estudiantes_en_semestre)
        i += 1

    context = {
        'total_estudiantes': Estudiante.objects.count(),
        'total_profesores': Profesor.objects.count(),
        'total_materias': Materia.objects.count(),
        'total_carreras': Carrera.objects.count(),
        'semestres': Semestre.objects.all().order_by('-nombre'),
        'recaudo_estimado': total_recaudado_estimado
    }
    return render(request, 'gestion/inicio.html', context)


# ==================== CARRERAS ====================
def lista_carreras(request):
    carreras = Carrera.objects.all()
    return render(request, 'gestion/carreras/lista.html', {'carreras': carreras})


def crear_carrera(request):
    if request.method == 'POST':
        form = CarreraForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Carrera creada exitosamente.')
            return redirect('lista_carreras')
    else:
        form = CarreraForm()
    return render(request, 'gestion/carreras/formulario.html', {'form': form, 'titulo': 'Crear Carrera'})


def editar_carrera(request, pk):
    carrera = get_object_or_404(Carrera, pk=pk)
    if request.method == 'POST':
        form = CarreraForm(request.POST, instance=carrera)
        if form.is_valid():
            form.save()
            messages.success(request, 'Carrera actualizada exitosamente.')
            return redirect('lista_carreras')
    else:
        form = CarreraForm(instance=carrera)
    return render(request, 'gestion/carreras/formulario.html', {'form': form, 'titulo': 'Editar Carrera'})


def eliminar_carrera(request, pk):
    carrera = get_object_or_404(Carrera, pk=pk)
    if request.method == 'POST':
        carrera.delete()
        messages.success(request, 'Carrera eliminada exitosamente.')
        return redirect('lista_carreras')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': carrera, 'volver': 'lista_carreras'})


# ==================== PROFESORES ====================
def lista_profesores(request):
    profesores = Profesor.objects.all()
    return render(request, 'gestion/profesores/lista.html', {'profesores': profesores})


def crear_profesor(request):
    if request.method == 'POST':
        form = ProfesorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profesor creado exitosamente.')
            return redirect('lista_profesores')
    else:
        form = ProfesorForm()
    return render(request, 'gestion/profesores/formulario.html', {'form': form, 'titulo': 'Crear Profesor'})


def editar_profesor(request, pk):
    profesor = get_object_or_404(Profesor, pk=pk)
    if request.method == 'POST':
        form = ProfesorForm(request.POST, instance=profesor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profesor actualizado exitosamente.')
            return redirect('lista_profesores')
    else:
        form = ProfesorForm(instance=profesor)
    return render(request, 'gestion/profesores/formulario.html', {'form': form, 'titulo': 'Editar Profesor'})


def eliminar_profesor(request, pk):
    profesor = get_object_or_404(Profesor, pk=pk)
    if request.method == 'POST':
        profesor.delete()
        messages.success(request, 'Profesor eliminado exitosamente.')
        return redirect('lista_profesores')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': profesor, 'volver': 'lista_profesores'})


# ==================== MATERIAS ====================
def lista_materias(request):
    materias = Materia.objects.select_related('profesor', 'carrera').all()
    return render(request, 'gestion/materias/lista.html', {'materias': materias})


def crear_materia(request):
    if request.method == 'POST':
        form = MateriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Materia creada exitosamente.')
            return redirect('lista_materias')
    else:
        form = MateriaForm()
    return render(request, 'gestion/materias/formulario.html', {'form': form, 'titulo': 'Crear Materia'})


def editar_materia(request, pk):
    materia = get_object_or_404(Materia, pk=pk)
    if request.method == 'POST':
        form = MateriaForm(request.POST, instance=materia)
        if form.is_valid():
            form.save()
            messages.success(request, 'Materia actualizada exitosamente.')
            return redirect('lista_materias')
    else:
        form = MateriaForm(instance=materia)
    return render(request, 'gestion/materias/formulario.html', {'form': form, 'titulo': 'Editar Materia'})


def eliminar_materia(request, pk):
    materia = get_object_or_404(Materia, pk=pk)
    if request.method == 'POST':
        materia.delete()
        messages.success(request, 'Materia eliminada exitosamente.')
        return redirect('lista_materias')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': materia, 'volver': 'lista_materias'})


# ==================== SEMESTRES ====================
def lista_semestres(request):
    semestres = Semestre.objects.all()
    return render(request, 'gestion/semestres/lista.html', {'semestres': semestres})


def crear_semestre(request):
    if request.method == 'POST':
        form = SemestreForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Semestre creado exitosamente.')
            return redirect('lista_semestres')
    else:
        form = SemestreForm()
    return render(request, 'gestion/semestres/formulario.html', {'form': form, 'titulo': 'Crear Semestre'})


def editar_semestre(request, pk):
    semestre = get_object_or_404(Semestre, pk=pk)
    if request.method == 'POST':
        form = SemestreForm(request.POST, instance=semestre)
        if form.is_valid():
            form.save()
            messages.success(request, 'Semestre actualizado exitosamente.')
            return redirect('lista_semestres')
    else:
        form = SemestreForm(instance=semestre)
    return render(request, 'gestion/semestres/formulario.html', {'form': form, 'titulo': 'Editar Semestre'})


def eliminar_semestre(request, pk):
    semestre = get_object_or_404(Semestre, pk=pk)
    if request.method == 'POST':
        semestre.delete()
        messages.success(request, 'Semestre eliminado exitosamente.')
        return redirect('lista_semestres')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': semestre, 'volver': 'lista_semestres'})


# ==================== ESTUDIANTES ====================
def lista_estudiantes(request):
    estudiantes = Estudiante.objects.select_related('carrera', 'semestre_actual').all()
    return render(request, 'gestion/estudiantes/lista.html', {'estudiantes': estudiantes})


def crear_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante creado exitosamente.')
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm()
    return render(request, 'gestion/estudiantes/formulario.html', {'form': form, 'titulo': 'Crear Estudiante'})


def editar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante actualizado exitosamente.')
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm(instance=estudiante)
    return render(request, 'gestion/estudiantes/formulario.html', {'form': form, 'titulo': 'Editar Estudiante'})


def eliminar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        estudiante.delete()
        messages.success(request, 'Estudiante eliminado exitosamente.')
        return redirect('lista_estudiantes')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': estudiante, 'volver': 'lista_estudiantes'})


def detalle_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    notas = Nota.objects.filter(estudiante=estudiante).select_related('materia', 'materia__profesor', 'semestre')
    return render(request, 'gestion/estudiantes/detalle.html', {'estudiante': estudiante, 'notas': notas})


# ==================== NOTAS ====================
def lista_notas(request):
    notas = Nota.objects.select_related('estudiante', 'materia', 'materia__profesor', 'semestre').all()
    return render(request, 'gestion/notas/lista.html', {'notas': notas})


def crear_nota(request):
    if request.method == 'POST':
        form = NotaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Nota registrada exitosamente.')
            return redirect('lista_notas')
    else:
        form = NotaForm()
    return render(request, 'gestion/notas/formulario.html', {'form': form, 'titulo': 'Registrar Nota'})


def editar_nota(request, pk):
    nota = get_object_or_404(Nota, pk=pk)
    if request.method == 'POST':
        form = NotaForm(request.POST, instance=nota)
        if form.is_valid():
            form.save()
            messages.success(request, 'Nota actualizada exitosamente.')
            return redirect('lista_notas')
    else:
        form = NotaForm(instance=nota)
    return render(request, 'gestion/notas/formulario.html', {'form': form, 'titulo': 'Editar Nota'})


def eliminar_nota(request, pk):
    nota = get_object_or_404(Nota, pk=pk)
    if request.method == 'POST':
        nota.delete()
        messages.success(request, 'Nota eliminada exitosamente.')
        return redirect('lista_notas')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': nota, 'volver': 'lista_notas'})

import os
import sys
import django

# Setup Django
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'universidad.settings')
django.setup()

from gestion.models import Carrera, Profesor, Materia, Semestre, Estudiante, Nota

print("Cargando datos iniciales...")

# Carreras
carreras_data = [
    ("Ingenieria de Sistemas", 10),
    ("Ingenieria Industrial", 10),
    ("Derecho", 10),
    ("Medicina", 12),
    ("Contaduria Publica", 10),
]

carreras = {}
for nombre, duracion in carreras_data:
    c, _ = Carrera.objects.get_or_create(nombre=nombre, defaults={'duracion_semestres': duracion})
    carreras[nombre] = c
    print(f"  Carrera: {nombre}")

# Profesores
profesores_data = [
    ("Carlos Mendoza", "1001234567", "Programacion"),
    ("Maria Rodriguez", "1007654321", "Bases de Datos"),
    ("Jorge Ramirez", "1009876543", "Matematicas"),
    ("Ana Torres", "1003456789", "Fisica"),
    ("Pedro Gutierrez", "1005678901", "Derecho Civil"),
    ("Laura Martinez", "1002345678", "Anatomia"),
    ("Fernando Lopez", "1008765432", "Contabilidad"),
    ("Sandra Herrera", "1004567890", "Redes"),
    ("Ricardo Castro", "1006789012", "Estadistica"),
    ("Patricia Vargas", "1001122334", "Algoritmos"),
]

profesores = {}
for nombre, cedula, esp in profesores_data:
    p, _ = Profesor.objects.get_or_create(cedula=cedula, defaults={'nombre': nombre, 'especialidad': esp})
    profesores[nombre] = p
    print(f"  Profesor: {nombre}")

# Semestres
semestres_data = [
    ("2025-1", 2500000.00, False),
    ("2025-2", 2650000.00, True),
    ("2026-1", 2800000.00, True),
]

semestres = {}
for nombre, precio, activo in semestres_data:
    s, _ = Semestre.objects.get_or_create(nombre=nombre, defaults={'precio': precio, 'activo': activo})
    semestres[nombre] = s
    print(f"  Semestre: {nombre} - ${precio}")

# Materias (10 materias con sus profesores y carreras)
materias_data = [
    ("Programacion I", "SIS101", 4, "Carlos Mendoza", "Ingenieria de Sistemas"),
    ("Bases de Datos", "SIS201", 4, "Maria Rodriguez", "Ingenieria de Sistemas"),
    ("Calculo I", "MAT101", 4, "Jorge Ramirez", "Ingenieria Industrial"),
    ("Fisica I", "FIS101", 3, "Ana Torres", "Ingenieria Industrial"),
    ("Derecho Civil", "DER101", 3, "Pedro Gutierrez", "Derecho"),
    ("Anatomia Humana", "MED101", 5, "Laura Martinez", "Medicina"),
    ("Contabilidad General", "CON101", 4, "Fernando Lopez", "Contaduria Publica"),
    ("Redes de Computadores", "SIS301", 3, "Sandra Herrera", "Ingenieria de Sistemas"),
    ("Estadistica I", "MAT201", 3, "Ricardo Castro", "Ingenieria Industrial"),
    ("Algoritmos y Estructuras", "SIS102", 4, "Patricia Vargas", "Ingenieria de Sistemas"),
]

materias = {}
for nombre, codigo, creditos, prof_nombre, carr_nombre in materias_data:
    m, _ = Materia.objects.get_or_create(
        codigo=codigo,
        defaults={
            'nombre': nombre,
            'creditos': creditos,
            'profesor': profesores[prof_nombre],
            'carrera': carreras[carr_nombre],
        }
    )
    materias[codigo] = m
    print(f"  Materia: {nombre} ({codigo}) - Prof: {prof_nombre}")

# Estudiantes
estudiantes_data = [
    ("Juan Perez", "2001234567", "Ingenieria de Sistemas", "2025-2"),
    ("Camila Garcia", "2007654321", "Ingenieria de Sistemas", "2025-2"),
    ("Andres Morales", "2009876543", "Ingenieria Industrial", "2026-1"),
    ("Valentina Rios", "2003456789", "Derecho", "2025-2"),
    ("Sebastian Diaz", "2005678901", "Medicina", "2026-1"),
    ("Isabella Ortiz", "2002345678", "Contaduria Publica", "2025-2"),
    ("Daniel Romero", "2008765432", "Ingenieria de Sistemas", "2026-1"),
    ("Sofia Castillo", "2004567890", "Ingenieria Industrial", "2025-2"),
]

estudiantes = {}
for nombre, cedula, carr_nombre, sem_nombre in estudiantes_data:
    e, _ = Estudiante.objects.get_or_create(
        cedula=cedula,
        defaults={
            'nombre': nombre,
            'carrera': carreras[carr_nombre],
            'semestre_actual': semestres[sem_nombre],
        }
    )
    estudiantes[nombre] = e
    print(f"  Estudiante: {nombre} - {carr_nombre}")

# Notas (cada estudiante tiene notas en varias materias)
notas_data = [
    # Juan Perez - Ingenieria de Sistemas
    ("Juan Perez", "SIS101", "2025-2", 4.2, 3.8, 4.0),
    ("Juan Perez", "SIS201", "2025-2", 3.5, 4.0, 3.7),
    ("Juan Perez", "SIS102", "2025-2", 3.0, 2.8, 3.5),
    # Camila Garcia - Ingenieria de Sistemas
    ("Camila Garcia", "SIS101", "2025-2", 4.5, 4.8, 4.2),
    ("Camila Garcia", "SIS201", "2025-2", 3.9, 4.1, 4.5),
    ("Camila Garcia", "SIS301", "2025-2", 4.0, 3.5, 4.3),
    # Andres Morales - Ingenieria Industrial
    ("Andres Morales", "MAT101", "2026-1", 3.0, 2.5, 3.2),
    ("Andres Morales", "FIS101", "2026-1", 2.8, 3.0, 2.5),
    ("Andres Morales", "MAT201", "2026-1", 3.5, 3.8, 3.2),
    # Valentina Rios - Derecho
    ("Valentina Rios", "DER101", "2025-2", 4.5, 4.7, 4.8),
    # Sebastian Diaz - Medicina
    ("Sebastian Diaz", "MED101", "2026-1", 3.8, 4.0, 3.5),
    # Isabella Ortiz - Contaduria
    ("Isabella Ortiz", "CON101", "2025-2", 4.0, 3.5, 4.2),
    # Daniel Romero - Ingenieria de Sistemas
    ("Daniel Romero", "SIS101", "2026-1", 2.5, 2.0, 2.8),
    ("Daniel Romero", "SIS102", "2026-1", 3.0, 3.5, 2.9),
    # Sofia Castillo - Ingenieria Industrial
    ("Sofia Castillo", "MAT101", "2025-2", 4.5, 4.2, 4.8),
    ("Sofia Castillo", "FIS101", "2025-2", 3.8, 4.0, 3.5),
]

for est_nombre, mat_codigo, sem_nombre, n1, n2, n3 in notas_data:
    Nota.objects.get_or_create(
        estudiante=estudiantes[est_nombre],
        materia=materias[mat_codigo],
        semestre=semestres[sem_nombre],
        defaults={'nota1': n1, 'nota2': n2, 'nota3': n3}
    )
    print(f"  Nota: {est_nombre} -> {mat_codigo} ({n1}, {n2}, {n3})")

print("\n=== DATOS CARGADOS EXITOSAMENTE ===")
print(f"  {Carrera.objects.count()} carreras")
print(f"  {Profesor.objects.count()} profesores")
print(f"  {Materia.objects.count()} materias")
print(f"  {Semestre.objects.count()} semestres")
print(f"  {Estudiante.objects.count()} estudiantes")
print(f"  {Nota.objects.count()} notas")

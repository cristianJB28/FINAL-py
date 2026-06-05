from django.db import models


class Carrera(models.Model):
    nombre = models.CharField(max_length=100)
    duracion_semestres = models.IntegerField(default=10)

    def __str__(self):
        return self.nombre


class Profesor(models.Model):
    nombre = models.CharField(max_length=100)
    cedula = models.CharField(max_length=20, unique=True)
    especialidad = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "Profesores"

    def __str__(self):
        return self.nombre


class Materia(models.Model):
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=20, unique=True)
    creditos = models.IntegerField(default=3)
    profesor = models.ForeignKey(Profesor, on_delete=models.CASCADE, related_name='materias')
    carrera = models.ForeignKey(Carrera, on_delete=models.CASCADE, related_name='materias')

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Semestre(models.Model):
    nombre = models.CharField(max_length=50)  # Ej: "2025-1", "2025-2"
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} - ${self.precio}"


class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    cedula = models.CharField(max_length=20, unique=True)
    carrera = models.ForeignKey(Carrera, on_delete=models.CASCADE, related_name='estudiantes')
    semestre_actual = models.ForeignKey(Semestre, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


class Nota(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='notas')
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE, related_name='notas')
    semestre = models.ForeignKey(Semestre, on_delete=models.CASCADE, related_name='notas')
    nota1 = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    nota2 = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    nota3 = models.DecimalField(max_digits=4, decimal_places=2, default=0)

    class Meta:
        unique_together = ('estudiante', 'materia', 'semestre')

    @property
    def promedio(self):
        return round((self.nota1 + self.nota2 + self.nota3) / 3, 2)

    @property
    def estado(self):
        return "Aprobado" if self.promedio >= 3.0 else "Reprobado"

    def __str__(self):
        return f"{self.estudiante.nombre} - {self.materia.nombre}: {self.promedio}"
